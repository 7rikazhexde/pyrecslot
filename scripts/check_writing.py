"""Check the format of commit messages and issues.

Run by prek on every commit message and every issue file, and in CI on pull requests.

A commit message has a subject and a reference to at least one issue:

    ✨ Add a window picker

    Refs: .issues/0065

An issue is a file in .issues with a fixed front matter and fixed sections. The table in
.issues/README.md is generated from the front matter with --write.

A finding names the file, the line and the rule.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections.abc import Iterator, Sequence
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_SUBJECT = 72

# Each emoji has one meaning, given in .issues/README.md. The release notes have the same list.
_GITMOJI = "💥 ✨ 🐛 🔒 ⚡ 💄 💬 🌐 ♻️ 🔥 📝 💡 🍱 📈 ✅ 🚨 🔧 🔨 👷 ⬆️ ⬇️ 📌 ➕ ➖ 🚚"  # noqa: RUF001
GITMOJI = frozenset(_GITMOJI.split())
_VERBS = """
Name Accept Adapt Add Adjust Align Allow Annotate Automate Block Break Build Bump Cancel Clarify
Close Copy Correct Create Crop Define Deprecate Derive Describe Detect Disable Display
Distinguish Document Eliminate Enable Enforce Evaluate Exclude Exit Explain Extend Extract Find
Fix Freeze Generate Give Group Handle Hide Ignore Improve Include Increase Install Keep Label
Limit Link List Localize Maintain Make Map Mark Mask Match Measure Merge Move Organize Override
Point Prepare Preserve Prevent Process Provide Publish Push Read Record Redraw Reduce Release
Remove Rename Replace Report Request Resolve Restore Retry Reveal Reword Rewrite Run Schedule
Select Send Serve Set Show Simplify Skip Split State Stop Store Summarize Support Translate Turn
Update Upgrade Use Validate Wait Warn Wrap Zoom
"""
VERBS = frozenset(_VERBS.split())
TYPES = ("feature", "bug", "performance", "security", "refactor", "test", "docs", "ci")
AREAS = (
    "reservation",
    "recording",
    "processing",
    "gui",
    "cli",
    "language",
    "discord",
    "distribution",
    "documentation",
    "development",
)
STATUSES = ("open", "in-progress", "done", "deferred")
SECTIONS = (
    "Cause",
    "Measurements",
    "Changes",
    "Result",
    "Behavior",
    "Decision",
    "Limitations",
    "Open",
)

# Words and characters that are not used in commit messages and issues.
WORDING = re.compile(
    r"\b(I|I'm|we|we're|my|our|ours|us|you|your|yours)\b(?!\.)|"
    r"\b(asked|wants?|wanted|noticed|tried|discussed|agreed|as requested|"
    r"say|says|said|tell|tells|told|ok|okay|oops|thanks|please|sorry|nice|perfect|great|"
    r"simply|just|really|actually|basically|kind of|a lot|stuff|things?|by hand|nobody)\b|"
    r"\b\w+n['\u2019]t\b|\b(it|that|there|let)['\u2019]s\b|"
    r"!(?!=)|[\u3040-\u30ff\u4e00-\u9fff]",
    re.IGNORECASE,
)
REFERENCE = re.compile(r"Refs: \.issues/\d{4}(, \.issues/\d{4})*")
RELEASE = re.compile(r"🔖 Release v\d+\.\d+\.\d+ \[skip ci\]")
DEPENDABOT = re.compile(r"⬆️ Bump .+")
FRONT_MATTER = re.compile(
    r"---\nid: (?P<id>\d+)\ntitle: (?P<title>.+)\ntype: (?P<type>.+)\narea: (?P<area>.+)\n"
    r"status: (?P<status>.+)\ncreated: (?P<created>\d{4}-\d\d-\d\d)\n---\n\n"
)
TABLE_START = "<!-- issues:start -->"
TABLE_END = "<!-- issues:end -->"


def wording(text: str) -> Iterator[tuple[int, str]]:
    """Yield the lines with unsuitable wording.

    Text in backticks and quotation marks is a name or a message, and is not checked.
    """
    for number, line in enumerate(text.splitlines(), 1):
        plain = re.sub(r'`[^`]*`|"[^"]*"', "", line)
        if found := WORDING.search(plain):
            yield number, f"unsuitable wording: {found.group(0)!r}"


def check_subject(subject: str) -> Iterator[str]:
    """Yield what is wrong with the subject of a commit message."""
    emoji, _, text = subject.partition(" ")
    if emoji not in GITMOJI:
        yield "the subject does not start with a gitmoji of the list"
    if text.partition(" ")[0] not in VERBS:
        yield "the subject does not start with an imperative verb of the list"
    if len(subject) > MAX_SUBJECT:
        yield f"the subject has more than {MAX_SUBJECT} characters"
    if subject.endswith("."):
        yield "the subject ends with a period"
    if re.search(r"#\d", subject):
        yield "the subject has the number of an issue or a pull request"
    yield from (rule for _, rule in wording(text))


def check_message(message: str, issues: Path) -> Iterator[str]:
    """Yield what is wrong with a commit message.

    Args:
        message: The whole message.
        issues: The folder with the issue files.
    """
    lines = [line for line in message.splitlines() if not line.startswith("#")]
    subject, body = (lines[0], lines[1:]) if lines else ("", [])
    if RELEASE.fullmatch(subject) or DEPENDABOT.fullmatch(subject):
        return
    yield from check_subject(subject)
    if body and body[0]:
        yield "the second line is not empty"
    text = [line for line in body if line]
    if len(text) != 1 or not REFERENCE.fullmatch(text[0]):
        yield 'the body is not one line in the form "Refs: .issues/0001, .issues/0002"'
        return
    for number in re.findall(r"\d{4}", text[0]):
        if not list(issues.glob(f"{number}-*.md")):
            yield f"issue {number} does not exist"


def check_issue(path: Path) -> Iterator[tuple[int, str]]:
    """Yield the line and the rule of everything that is wrong with an issue file."""
    text = path.read_text(encoding="utf-8")
    front = FRONT_MATTER.match(text)
    if not re.fullmatch(r"\d{4}-[a-z0-9]+(-[a-z0-9]+)*\.md", path.name):
        yield 1, "the file name is not in the form 0001-short-title.md"
    if not front:
        yield 1, "the front matter is not id, title, type, area, status, created"
        return
    if not path.name.startswith(f"{int(front['id']):04d}-"):
        yield 2, "the id is not the number of the file name"
    if front["title"].partition(" ")[0] not in VERBS or front["title"].endswith("."):
        yield 3, "the title does not start with a verb of the list, or ends with a period"
    for line, (key, allowed) in enumerate(
        (("type", TYPES), ("area", AREAS), ("status", STATUSES)), 4
    ):
        if front[key] not in allowed:
            yield line, f"the {key} is not one of: {', '.join(allowed)}"

    sections: list[str] = []
    for line in text.splitlines():
        if line.startswith("#"):
            sections.append(line.removeprefix("## "))
    if [s for s in SECTIONS if s in sections] != sections:
        yield 1, f"the sections are not in this list and order: {', '.join(SECTIONS)}"
    if "Changes" not in sections and "Decision" not in sections:
        yield 1, "there is no section Changes or Decision"
    if text[front.end() :].startswith("#"):
        yield 1, "there is no summary before the first section"
    if ("- [ ]" in text) == (front["status"] == "done"):
        yield 6, "a done issue has open tasks, or another issue has none"
    yield from wording(text)


def table(issues: Path) -> str:
    """The issues as one table per area, built from the front matter."""
    rows: dict[str, list[str]] = {area: [] for area in AREAS}
    for path in sorted(issues.glob("[0-9]*.md")):
        if (front := FRONT_MATTER.match(path.read_text(encoding="utf-8"))) and front[
            "area"
        ] in rows:
            rows[front["area"]].append(
                f"| [{int(front['id']):04d}]({path.name}) | {front['title']} | {front['type']} "
                f"| {front['status']} |\n"
            )
    return "\n".join(
        f"### {area.upper() if area in ('gui', 'cli') else area.capitalize()}\n\n"
        f"| ID | Title | Type | Status |\n| --- | --- | --- | --- |\n{''.join(lines)}"
        for area, lines in rows.items()
        if lines
    )


def updated_readme(issues: Path) -> str:
    """The text of the README in the issue folder with a current table."""
    text = (issues / "README.md").read_text(encoding="utf-8")
    head, _, rest = text.partition(TABLE_START)
    _, _, tail = rest.partition(TABLE_END)
    return f"{head}{TABLE_START}\n\n{table(issues)}\n{TABLE_END}{tail}"


def check_issues(issues: Path) -> Iterator[str]:
    """Yield what is wrong with all issue files and their table."""
    for path in sorted(issues.glob("*.md")):
        if path.name != "README.md":
            yield from (f".issues/{path.name}:{line}: {rule}" for line, rule in check_issue(path))
    if (issues / "README.md").read_text(encoding="utf-8") != updated_readme(issues):
        yield ".issues/README.md: the table is outdated; run scripts/check_writing.py --write"


def git(*args: str) -> str:
    """The output of a git command in the repository."""
    return subprocess.run(
        ["git", *args], cwd=ROOT, check=True, capture_output=True, encoding="utf-8"
    ).stdout


def check_pull_request(event: Path, issues: Path) -> Iterator[str]:
    """Yield what is wrong with the title and the commits of a pull request.

    Args:
        event: The file in which GitHub Actions describes the pull request.
        issues: The folder with the issue files.
    """
    pull = json.loads(event.read_text(encoding="utf-8"))["pull_request"]
    yield from (f"pull request title: {rule}" for rule in check_subject(pull["title"]))
    commits = git("rev-list", "--no-merges", f"{pull['base']['sha']}..{pull['head']['sha']}")
    for commit in commits.split():
        message = git("show", "-s", "--format=%B", commit)
        yield from (f"commit {commit[:7]}: {rule}" for rule in check_message(message, issues))


def main(argv: Sequence[str] | None = None) -> int:
    """Check the issues, a message or a pull request; the exit code is 1 on a finding."""
    parser = argparse.ArgumentParser(description="Check commit messages and issues.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--message", type=Path, help="check the commit message in this file")
    mode.add_argument("--pull-request", type=Path, help="check the pull request of this event")
    mode.add_argument("--write", action="store_true", help="update the table of the issues")
    args = parser.parse_args(argv)
    # The rules and the messages contain emoji; a Windows console may use another encoding.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    issues = ROOT / ".issues"
    if args.message:
        message = args.message.read_text(encoding="utf-8")
        found = [f"commit message: {rule}" for rule in check_message(message, issues)]
    elif args.pull_request:
        found = list(check_pull_request(args.pull_request, issues))
    else:
        if args.write:
            (issues / "README.md").write_text(
                updated_readme(issues), encoding="utf-8", newline="\n"
            )
        found = list(check_issues(issues))
    for line in found:
        print(line)
    if found:
        print(f"{len(found)} finding(s). The rules are in .issues/README.md.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
