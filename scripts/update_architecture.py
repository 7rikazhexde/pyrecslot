"""Keep ARCHITECTURE.md and its picture the same as the code.

Run by prek on every commit and in CI. The picture of the folders is an SVG file for each
language and theme: the boxes have fixed places (``BOXES``), and the arrows come from the
imports. The trees of the files are made from ``architecture.toml``, which says what each file
is for. The script fails if a file is missing there, or stands there without need. The trees
stand between markers in the documents; the rest is written by hand and left alone:

    <!-- begin: source --> ... <!-- end: source -->

Like a formatter, the script rewrites the files and ends with exit code 1 when something
changed. With ``--check`` it only reports.
"""

from __future__ import annotations

import ast
import html
import math
import subprocess
import sys
import tomllib
from collections.abc import Iterable, Iterator, Mapping, Sequence
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parent.parent
DOCUMENTS = {"en": "ARCHITECTURE.md", "ja": "ARCHITECTURE.ja.md"}
ROLES = "scripts/architecture.toml"
PICTURE = "docs/assets/img/folders-{language}-{theme}.svg"
PACKAGE = "src/recslot"
LANGUAGES = ("en", "ja")
# The two ways to start recslot. They stand above the other folders.
ENTRIES = ("gui", "cli")
# Messages only, no code.
NO_CODE = ("locales",)

# What each folder is for, in the order of LANGUAGES: a few words for the picture.
FOLDERS = {
    "cli": ("commands", "コマンド"),
    "console": ("terminal", "ターミナル"),
    "cropping": ("crop and resize", "クロップとリサイズ"),
    "discord": ("notifications and bot", "通知とボット"),
    "gui": ("window", "画面"),
    "recording": ("picture and sound", "映像と音の録画"),
    "reservation": ("a reservation, start to end", "予約と録画の進行"),
}
# The title above the tree of its files. "" is src/recslot itself.
HEADINGS = {
    "gui": ("the window of recslot", "recslot の画面"),
    "cli": ("the recslot command", "recslot コマンド"),
    "reservation": (
        "a reservation: waiting, starting, stopping, moving the file",
        "予約の待機、録画の開始と停止、ファイルの移動",
    ),
    "recording": ("recording picture and sound", "映像と音の録画"),
    "cropping": ("cropping and resizing videos", "動画のクロップとリサイズ"),
    "discord": ("notifications and the status bot", "通知と、状況を答えるボット"),
    "console": ("terminal output and questions", "ターミナルへの表示と質問"),
    "": ("settings, language and what else all parts use", "設定や言語など"),
    "locales": ("the messages in both languages", "画面や通知に出す文章"),
}
# The same for the folders of the tests that differ. "" is tests itself.
TEST_HEADINGS = {
    **{name: words for name, words in HEADINGS.items() if name not in ("", "locales")},
    "": (
        "the shared setup and more",
        "共通の準備など",
    ),
    "project": ("development scripts and packaging", "開発用のスクリプトと配布物"),
}


def anchor(source: str) -> str:
    """The id of a source file in the documents, from its path inside the package.

    GitHub puts ``user-content-`` before every id that lacks it, and then its own script follows
    the link, which does not open a closed folder. With the prefix already in the id and the link,
    the browser follows the link and opens the folder. GitHub looks for ids in lower case.
    """
    return "user-content-source-" + source.replace("/", "-").lower()


class Role(NamedTuple):
    """What a file is for, and which systems use it; no systems means all of them.

    ``tests`` is the source file that a test is named after, by its path inside the package.
    """

    en: str
    ja: str
    system: str = ""
    tests: str = ""

    def words(self, language: str) -> str:
        """The description in one language as HTML, with the systems or a link to the source."""
        if self.tests:
            name = html.escape(self.tests.rpartition("/")[2])
            link = f'<a href="#{html.escape(anchor(self.tests))}">{name}</a>'
            return f"Tests {link}" if language == "en" else f"{link} のテスト"
        return html.escape(self.plain(language), quote=False)

    def plain(self, language: str) -> str:
        """The description in one language, with the systems."""
        if language == "en":
            return f"{self.en} ({self.system} only)" if self.system else self.en
        system = self.system.replace(" and ", " と ")
        return f"{self.ja}（{system} のみ）" if system else self.ja


PACKAGE_FILE = Role("Makes the folder a Python package", "フォルダを Python のパッケージにする")


class Box(NamedTuple):
    """A folder in the picture: its place, its size, and its color on a light and a dark page."""

    x: int
    y: int
    width: int
    height: int
    light: str
    dark: str


BOXES = {
    "gui": Box(250, 8, 160, 52, "#ffd3ea", "#7a2656"),
    "cli": Box(450, 8, 160, 52, "#d5efb0", "#40601a"),
    "console": Box(24, 134, 190, 84, "#c4eee6", "#14594e"),
    "reservation": Box(325, 134, 210, 84, "#cfe0ff", "#234a8c"),
    "discord": Box(646, 134, 190, 84, "#e0d4ff", "#51388f"),
    "recording": Box(24, 318, 220, 84, "#ffd2c7", "#7a3021"),
    "cropping": Box(616, 318, 220, 84, "#ffe59a", "#6b5200"),
}
SIZE = (860, 424)
INK = {"light": "#14171f", "dark": "#eef0f5"}
FRAME = {"light": "#8a93a5", "dark": "#7d879b"}
# The line between two folders, wherever one can use the other.
LINES: dict[tuple[str, str], tuple[tuple[int, int], ...]] = {
    ("console", "reservation"): ((214, 176), (325, 176)),
    ("reservation", "discord"): ((535, 176), (646, 176)),
    ("console", "discord"): ((119, 134), (119, 122), (741, 122), (741, 134)),
    ("console", "recording"): ((119, 218), (119, 318)),
    ("console", "cropping"): ((190, 218), (616, 340)),
    ("reservation", "recording"): ((375, 218), (215, 318)),
    ("reservation", "cropping"): ((485, 218), (645, 318)),
    ("discord", "recording"): ((670, 218), (244, 340)),
    ("discord", "cropping"): ((741, 218), (741, 318)),
    ("recording", "cropping"): ((244, 360), (616, 360)),
}


class Label(NamedTuple):
    """What a folder uses another one for, and where that stands: x, y and the SVG anchor."""

    en: str
    ja: str
    x: int
    y: int
    anchor: str


# An arrow without an entry here is drawn without words.
LABELS = {
    ("reservation", "console"): Label("messages", "表示", 270, 166, "middle"),
    ("reservation", "discord"): Label("notify", "通知", 590, 204, "middle"),
    ("discord", "reservation"): Label("read state", "予約の状態", 590, 158, "middle"),
    ("console", "recording"): Label("Windows calls", "Windows の機能", 129, 272, "start"),
    ("reservation", "recording"): Label("record", "録画", 306, 246, "end"),
    ("recording", "reservation"): Label("file names", "保存する名前", 322, 288, "start"),
    ("reservation", "cropping"): Label("crop", "クロップ", 578, 260, "start"),
    ("discord", "cropping"): Label("progress", "処理の状態", 751, 272, "start"),
    ("recording", "cropping"): Label("area to keep", "残す範囲", 430, 350, "middle"),
}


def needs_role(path: str, source: str) -> bool:
    """Whether a file needs a description: all but an ``__init__.py`` without code."""
    if not path.endswith("__init__.py"):
        return True
    body = ast.parse(source).body
    return any(not (isinstance(x, ast.Expr) and isinstance(x.value, ast.Constant)) for x in body)


def tree(title: str, files: Mapping[str, Role], language: str) -> str:
    """Draw the files of a folder as a tree, each with what it is for beside it.

    Args:
        title: The folder, for the first line. The block is HTML, as a code block of Markdown
            cannot hold links. Each file name links to the file. That of a source file has an id,
            too, which its test links to.
        files: The files by their path inside the folder. Those of a folder inside it stand
            together, where the first of them is.
        language: One of ``LANGUAGES``.
    """
    # The start of the line, the same as HTML, and the words.
    rows: list[tuple[str, str, str]] = []
    inside_package = f"{title}/".removeprefix(f"{PACKAGE}/")
    is_source = inside_package != f"{title}/"

    def add(files: Mapping[str, Role], indent: str, folder: str) -> None:
        inside: dict[str, dict[str, Role]] = {}
        for path, role in files.items():
            name, slash, rest = path.partition("/")
            inside.setdefault(name + slash, {})[rest] = role
        for number, (name, entries) in enumerate(inside.items(), 1):
            last = number == len(inside)
            branch = indent + ("└── " if last else "├── ")
            shown = html.escape(name)
            if name.endswith("/"):
                rows.append((branch + name, branch + shown, ""))
                add(entries, indent + ("    " if last else "│   "), folder + name)
            else:
                path = folder + name
                target = html.escape(f"{PACKAGE}/{path}" if is_source else path)
                mark = f'id="{html.escape(anchor(path))}" ' if is_source else ""
                shown = f'<a {mark}href="{target}">{shown}</a>'
                rows.append((branch + name, branch + shown, entries[""].words(language)))

    add(files, "", inside_package)
    width = max(len(start) for start, _, words in rows if words)
    lines = [
        f"{shown}{' ' * (width - len(start))}  # {words}" if words else shown
        for start, shown, words in rows
    ]
    return "\n".join([f"<pre>{html.escape(title)}/", *lines]) + "</pre>"


def trees(
    base: str, roles: Mapping[str, Role], headings: Mapping[str, tuple[str, str]], language: str
) -> str:
    """Make a tree that can be folded for each folder: open for the source, closed for the tests.

    Args:
        base: The folder that holds them all.
        roles: What the files are for, by their path inside ``base``.
        headings: The folders in their order, with a few words on each.
        language: One of ``LANGUAGES``.

    Raises:
        ValueError: A folder has no heading.
    """
    folders: dict[str, dict[str, Role]] = {name: {} for name in headings}
    for path, role in roles.items():
        folder, slash, name = path.partition("/")
        if not slash:
            folder, name = "", path
        if folder not in folders:
            raise ValueError(f"the headings in the script have no entry for {base}/{folder}")
        folders[folder][name] = role
    # The preview of VS Code does not open a closed folder when a link leads into it.
    start = "<details open>" if base == PACKAGE else "<details>"
    out = []
    for folder, files in folders.items():
        if not files:
            continue
        words = headings[folder][LANGUAGES.index(language)]
        if language == "ja":
            title = f"<b>{folder or f'{base} 直下'}</b>（{words}）"
        else:
            title = f"<b>{folder or f'{base} itself'}</b>: {words}"
        drawn = tree(f"{base}/{folder}".rstrip("/"), files, language)
        out.append(f"{start}\n<summary>{title}</summary>\n\n{drawn}\n\n</details>")
    return "\n\n".join(out)


def all_roles(paths: Iterable[str], described: Mapping[str, Role]) -> dict[str, Role]:
    """Add the files that need no description: package files, and tests named after a source.

    Args:
        paths: All files of the part.
        described: Those that ``architecture.toml`` describes, in the order to show them.
    """
    paths = list(paths)
    found = {
        path: PACKAGE_FILE
        for path in paths
        if path.endswith("__init__.py") and path not in described
    }
    found |= described
    for path in paths:
        if path not in found:
            folder, slash, name = path.rpartition("/")
            found[path] = Role("", "", tests=f"{folder}{slash}{name.removeprefix('test_')}")
    return found


def without_source(tests: Iterable[str], sources: Iterable[str]) -> set[str]:
    """The test files that are not named after a source file, and the shared ones."""
    sources = set(sources)
    found = set()
    for path in tests:
        folder, slash, name = path.rpartition("/")
        named = f"{folder}{slash}{name.removeprefix('test_')}"
        if name != "__init__.py" and not (name.startswith("test_") and named in sources):
            found.add(path)
    return found


def load_roles(root: Path, part: str, needed: set[str]) -> dict[str, Role]:
    """Read what the files are for.

    Args:
        root: The repository.
        part: The table in the file: ``source`` or ``tests``.
        needed: The files that must be there, and no others.

    Raises:
        ValueError: Files are missing or left over, or a description is empty.
    """
    with (root / ROLES).open("rb") as file:
        entries = tomllib.load(file)[part]
    if missing := sorted(needed - set(entries)):
        raise ValueError(f"{ROLES} [{part}] must say what these are for: {', '.join(missing)}")
    if gone := sorted(set(entries) - needed):
        raise ValueError(f"{ROLES} [{part}] has files that need no line: {', '.join(gone)}")
    for path, entry in entries.items():
        if not (entry.get("en") and entry.get("ja")):
            raise ValueError(f"{ROLES} [{part}] needs en and ja for {path}")
    return {path: Role(**entry) for path, entry in entries.items()}


def imported(source: str, module: str, is_package: bool) -> Iterator[str]:
    """Yield the full names that a module imports, also inside functions.

    Args:
        source: Its code.
        module: Its own full name, which relative imports start from.
        is_package: Whether it is an ``__init__.py``.
    """
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            yield from (alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            base = node.module or ""
            if node.level:
                parts = module.split(".")
                parts = parts[: len(parts) - node.level + is_package]
                base = ".".join([*parts, base] if base else parts)
            yield from (f"{base}.{alias.name}" for alias in node.names)


def folder_uses(sources: Mapping[str, str]) -> dict[str, set[str]]:
    """Which folder of the package uses which others.

    Args:
        sources: The code of each Python file, by its path inside the package.
    """
    folders = {path.partition("/")[0] for path in sources if "/" in path}
    uses: dict[str, set[str]] = {name: set() for name in sorted(folders - set(NO_CODE))}
    for path, source in sources.items():
        folder, slash, _ = path.partition("/")
        if not slash or folder not in uses:
            continue
        is_package = path.endswith("__init__.py")
        module = "recslot." + path.removesuffix(".py").removesuffix("/__init__").replace("/", ".")
        for name in imported(source, module, is_package):
            parts = name.split(".")
            if parts[0] == "recslot" and len(parts) > 1 and parts[1] in uses:
                uses[folder].add(parts[1])
        uses[folder].discard(folder)
    return uses


def shifted(points: Sequence[tuple[int, int]], distance: float) -> Iterator[tuple[float, float]]:
    """Move a line to its right, so that the arrows of both directions stand side by side."""
    (x1, y1), (x2, y2) = points[0], points[-1]
    length = math.hypot(x2 - x1, y2 - y1)
    if y1 == y2:
        across = (0.0, distance if x2 > x1 else -distance)
    else:  # Along the edges of the boxes, so that the ends still touch them.
        across = (-math.copysign(distance * length / abs(y2 - y1), y2 - y1), 0.0)
    yield from ((x + across[0], y + across[1]) for x, y in points)


def arrows(uses: Mapping[str, set[str]], language: str) -> Iterator[str]:
    """Yield the arrows between the folders below the entries, with their words."""
    for (first, second), points in LINES.items():
        both = second in uses[first] and first in uses[second]
        for name, other, way in ((first, second, points), (second, first, points[::-1])):
            if other not in uses[name]:
                continue
            path = "L".join(f"{x:g} {y:g}" for x, y in shifted(way, 9 if both else 0))
            yield f'<path d="M{path}" marker-end="url(#head)"/>'
            if label := LABELS.get((name, other)):
                text = label.ja if language == "ja" else label.en
                yield (
                    f'<text x="{label.x}" y="{label.y}" text-anchor="{label.anchor}">{text}</text>'
                )


def entry_note(uses: Mapping[str, set[str]], language: str) -> str:
    """Say which of the folders below the entries use."""
    parts = set(uses) - set(ENTRIES)
    missing = [(entry, sorted(parts - uses[entry])) for entry in ENTRIES]
    if language == "ja":
        gaps = [f"{entry} は {'、'.join(names)} 以外" for entry, names in missing if names]
        return "、".join(gaps) + "を使う" if gaps else "どちらも、下のすべてを使う"
    gaps = [f"{entry}: all but {', '.join(names)}" for entry, names in missing if names]
    return "; ".join(gaps) if gaps else "both use everything below"


def picture(uses: Mapping[str, set[str]], language: str, theme: str) -> str:
    """Draw which folder uses which.

    Args:
        uses: The result of ``folder_uses``.
        language: One of ``LANGUAGES``.
        theme: ``light`` or ``dark``.

    Raises:
        ValueError: The folders of the code are not the ones that have a box, or a folder
            below uses an entry, which the picture has no place for.
    """
    if set(uses) != set(BOXES):
        names = ", ".join(sorted(set(uses) ^ set(BOXES)))
        raise ValueError(f"BOXES, LINES and FOLDERS do not match the folders in the code: {names}")
    for name in sorted(set(uses) - set(ENTRIES)):
        if up := sorted(uses[name] & set(ENTRIES)):
            raise ValueError(f"the picture has no place for: {name} uses {', '.join(up)}")
    width, height = SIZE
    ink, frame = INK[theme], FRAME[theme]
    title = "recslot のフォルダの関係" if language == "ja" else "How recslot's folders are related"
    font = "system-ui, 'Segoe UI', 'Hiragino Sans', 'Noto Sans JP', 'Noto Sans CJK JP', sans-serif"
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}"'
        f' width="{width}" height="{height}" role="img" font-family="{font}">',
        f"<title>{title}</title>",
        '<defs><marker id="head" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8"'
        f' markerHeight="8" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{ink}"/>'
        "</marker></defs>",
        f'<rect x="8" y="110" width="{width - 16}" height="{height - 118}" rx="12" fill="none"'
        f' stroke="{frame}" stroke-width="1.5" stroke-dasharray="6 5"/>',
    ]
    for name, box in BOXES.items():
        color = box.light if theme == "light" else box.dark
        middle, center = box.x + box.width // 2, box.y + box.height // 2
        words = FOLDERS[name][LANGUAGES.index(language)]
        out += [
            f'<rect x="{box.x}" y="{box.y}" width="{box.width}" height="{box.height}" rx="8"'
            f' fill="{color}"/>',
            f'<g fill="{ink}" text-anchor="middle"><text x="{middle}" y="{center - 3}"'
            f' font-size="17" font-weight="600">{name}</text>'
            f'<text x="{middle}" y="{center + 17}" font-size="14">{words}</text></g>',
        ]
    out.append(f'<g stroke="{ink}" stroke-width="1.7" fill="none">')
    drawn = list(arrows(uses, language))
    out += [line for line in drawn if line.startswith("<path")]
    gui, cli = (BOXES[name] for name in ENTRIES)
    top = gui.y + gui.height // 2
    if "cli" in uses["gui"] or "gui" in uses["cli"]:
        start = ' marker-start="url(#head)"' if "gui" in uses["cli"] else ""
        end = ' marker-end="url(#head)"' if "cli" in uses["gui"] else ""
        out.append(f'<path d="M{gui.x + gui.width} {top}L{cli.x} {top}"{start}{end}/>')
    for box, x in ((gui, gui.x + 30), (cli, cli.x + cli.width - 30)):
        out.append(f'<path d="M{x} {box.y + box.height}L{x} 109" marker-end="url(#head)"/>')
    out += ["</g>", f'<g fill="{ink}" font-size="14">']
    out.append(
        f'<text x="{width // 2}" y="90" text-anchor="middle">{entry_note(uses, language)}</text>'
    )
    out += [line for line in drawn if line.startswith("<text")]
    return "\n".join([*out, "</g>", "</svg>"]) + "\n"


def fill(text: str, sections: Mapping[str, str]) -> str:
    """Put each section between its markers.

    Args:
        text: The document.
        sections: The new content by marker name.

    Raises:
        ValueError: A marker is missing, or there twice.
    """
    for name, content in sections.items():
        begin, end = f"<!-- begin: {name} -->", f"<!-- end: {name} -->"
        if text.count(begin) != 1 or text.count(end) != 1 or text.index(begin) > text.index(end):
            raise ValueError(f"needs {begin} and then {end}, once each")
        before, _, rest = text.partition(begin)
        after = rest.partition(end)[2]
        text = f"{before}{begin}\n\n{content}\n\n{end}{after}"
    return text


def tracked(root: Path, folder: str) -> list[str]:
    """The files below a folder that are in the Git index and on the disk."""
    done = subprocess.run(
        ["git", "ls-files", "-z", "--", folder], cwd=root, capture_output=True, check=True
    )
    paths = done.stdout.decode("utf-8").split("\0")
    return sorted(path for path in paths if path and (root / path).is_file())


def generated(root: Path) -> dict[str, str]:
    """Make the whole new text of each file that follows the code, by its path.

    Raises:
        ValueError: A document or the tables above do not fit the code.
    """
    files = {path.removeprefix(f"{PACKAGE}/"): path for path in tracked(root, PACKAGE)}
    tests = [path.removeprefix("tests/") for path in tracked(root, "tests")]
    sources = {
        name: (root / path).read_text(encoding="utf-8")
        for name, path in files.items()
        if name.endswith(".py")
    }
    uses = folder_uses(sources)
    needed = {name for name in files if needs_role(name, sources.get(name, ""))}
    roles = load_roles(root, "source", needed)
    test_roles = load_roles(root, "tests", without_source(tests, sources))
    result = {}
    for language in LANGUAGES:
        for theme in ("light", "dark"):
            path = PICTURE.format(language=language, theme=theme)
            result[path] = picture(uses, language, theme)
        sections = {
            "source": trees(PACKAGE, all_roles(files, roles), HEADINGS, language),
            "tests": trees("tests", all_roles(tests, test_roles), TEST_HEADINGS, language),
        }
        name = DOCUMENTS[language]
        try:
            result[name] = fill((root / name).read_text(encoding="utf-8"), sections)
        except ValueError as error:
            raise ValueError(f"{name}: {error}") from error
    return result


def main(argv: Sequence[str] | None = None, root: Path = ROOT) -> int:
    """Bring the files up to date, or only say whether they are.

    Returns:
        0 if all files were right, 1 if one was not.
    """
    check = "--check" in (sys.argv[1:] if argv is None else argv)
    try:
        new = generated(root)
    except ValueError as error:
        print(f"update_architecture.py: {error}")
        return 1
    old = {
        name: (root / name).read_text(encoding="utf-8") if (root / name).exists() else None
        for name in new
    }
    changed = [name for name in new if new[name] != old[name]]
    if not changed:
        return 0
    if check:
        print("These files do not match the code. Run: python scripts/update_architecture.py")
    else:
        for name in changed:
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(new[name], encoding="utf-8", newline="\n")
        print("Updated to match the code. Look at these files and add them to the commit:")
    print("\n".join(f"  {name}" for name in changed))
    return 1


if __name__ == "__main__":
    sys.exit(main())
