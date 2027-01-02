// ocr WORDFILE FILES...: counts of forbidden words and of the old name in the text of pictures; never prints a forbidden word.
import Vision
import AppKit
let a = CommandLine.arguments
var words = try! String(contentsOfFile: a[1], encoding: .utf8).split(separator: "\n").map { $0.trimmingCharacters(in: .whitespaces).lowercased() }.filter { $0.count >= 2 }
let full = NSFullUserName().lowercased()
words += [NSUserName().lowercased(), full, (Host.current().localizedName ?? "").lowercased(), String(ProcessInfo.processInfo.hostName.lowercased().split(separator: ".").first ?? "")]
words += full.split(separator: " ").map(String.init).filter { $0.count >= ($0.allSatisfy { $0.isASCII } ? 4 : 2) }
words = Array(Set(words.filter { $0.count >= 2 && !["localhost", "mac"].contains($0) }))
print("words looked for:", words.count)
var bad = 0, old = 0, paths = 0, empty = 0, lines = 0
let old1 = try! NSRegularExpression(pattern: "(?<![a-z])recslot"), real = try! NSRegularExpression(pattern: "/users/|/home/|c:\\\\")
for f in a.dropFirst(2) {
  guard let i = NSImage(contentsOfFile: f), let c = i.cgImage(forProposedRect: nil, context: nil, hints: nil) else { print("unreadable", (f as NSString).lastPathComponent); continue }
  let r = VNRecognizeTextRequest(); r.recognitionLevel = .accurate; r.usesLanguageCorrection = false; r.recognitionLanguages = ["ja-JP", "en-US"]
  try! VNImageRequestHandler(cgImage: c).perform([r])
  let t = (r.results ?? []).compactMap { $0.topCandidates(1).first?.string.lowercased() }
  lines += t.count; if t.isEmpty { empty += 1 }
  for s in t {
    let n = NSRange(s.startIndex..., in: s), flat = s.replacingOccurrences(of: " ", with: "")
    if words.contains(where: { s.contains($0) || flat.contains($0.replacingOccurrences(of: " ", with: "")) }) { bad += 1; print("NAME in", (f as NSString).lastPathComponent) }
    if real.firstMatch(in: s, range: n) != nil { paths += 1; print("PATH in", (f as NSString).lastPathComponent) }
    if old1.firstMatch(in: s, range: n) != nil { old += 1; print("OLD?", (f as NSString).lastPathComponent, words.contains(where: { s.contains($0) }) ? "(line hidden)" : s) }
  }
}
print("files", a.count - 2, "lines", lines, "without text", empty, "| names", bad, "real paths", paths, "old name", old)
