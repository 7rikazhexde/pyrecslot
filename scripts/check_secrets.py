"""Stop a commit that would publish a secret or personal data.

Run by prek on the files, the message and the author of every commit, and in CI on every file
and on the title, the text and the commits of every pull request.
A finding names the file, the line and the kind, never the value: CI logs are public.

A check cannot read a picture. Each picture and video must therefore be looked at, and its
hash recorded, before it can be committed:

    uv run python scripts/check_secrets.py --reviewed docs/src/assets/screenshots/gui-en.png

The name of this PC and of its user are stopped too; the check asks the system for them. Other
words that only this PC should know (a private folder, the name of another PC, say) go into
.git/info/private-words, one per line. That file is never committed.
"""

from __future__ import annotations

import argparse
import getpass
import hashlib
import itertools
import json
import os
import platform
import re
import subprocess
import sys
from collections.abc import Iterator, Sequence
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REVIEWED = ROOT / ".github" / "reviewed-media.json"
MEDIA = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".mp4", ".webm", ".mkv", ".mov", ".ico", ".bmp"}

# Files of a pyrecslot user or of this PC; none belongs in the repository.
PRIVATE_FILES = re.compile(
    r"(^|/)(config\.toml(\.bak)?|state\.json|stop\.request|\.env(\..+)?|\.pypirc"
    r"|worklog\.md|test-report\.md|[^/]+\.(log|pem|key|pfx))$",
    re.IGNORECASE,
)

SECRETS = {
    "Discord bot token": re.compile(rb"\b[MNO][\w-]{22,28}\.[\w-]{6,7}\.[\w-]{27,}"),
    "Discord webhook URL": re.compile(
        rb"discord(?:app)?\.com/api/(?:v\d+/)?webhooks/\d{17,20}/[\w-]{50,}"
    ),
    "PyPI token": re.compile(rb"\bpypi-[\w-]{50,}"),
    "GitHub token": re.compile(rb"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_\w{50,})"),
    "private key": re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
}
# A page of Claude that belongs to one account, its ID, or a line that Claude adds by itself.
CLAUDE_LINK = re.compile(
    rb"claude\.ai/(?:[\w-]+/)*(?:session|project|chat|share|artifact|public)"
    rb"|\b(?:session|cse|cmsg|chan)_01\w{16,}"
    rb"|Claude-Session\s*:",
    re.IGNORECASE,
)
MAIL = re.compile(
    rb"(?<![\w.%+-])[\w.%+-]{2,}(?:\[bot\])?@(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}(?![\w-])"
)
# Addresses of services, and the domains that RFC 2606 keeps for examples.
PUBLIC_MAIL = re.compile(
    rb"(?:noreply@(?:anthropic|github)\.com|(?:git|support)@github\.com"
    rb"|semantic-release-bot@martynus\.net|.+@users\.noreply\.github\.com"
    rb"|.+@(?:.+\.)?example\.(?:com|net|org)|.+\.(?:example|invalid|test))",
    re.IGNORECASE,
)
DISCORD_ID = re.compile(rb"(?<![\w.])\d{17,20}(?![\w.])")
USER_FOLDER = re.compile(rb"[A-Za-z]:[\\/]+Users[\\/]+([^\\/\s\"'`<>|:*?,;)\]]+)", re.IGNORECASE)
# Mac, Linux, and the /c/Users and /mnt/c/Users of Git Bash and WSL. "C:/Users" is above.
HOME_FOLDER = re.compile(
    rb"(?:(?<![\w.])(?<!\b[A-Za-z]:)|(?<=/[A-Za-z]))"
    rb"/(?:Users|home)/([^/\\\s\"'`<>|:*?,;(){}\[\]$&]+)",
    re.IGNORECASE,
)

# Made up for the documentation and the tests.
EXAMPLE_USERS = {b"a", b"me", b"name", b"user", b"someone", b"someone2", b"public"}
EXAMPLE_USERS |= {b"pyrecslot-test-home", "ユーザー名".encode()}
# Accounts that every computer of a kind has.
EXAMPLE_USERS |= {b"shared", b"runner"}


def is_example_id(number: bytes) -> bool:
    """One digit repeated, or digits counting up or down."""
    steps = {(b - a) % 10 for a, b in itertools.pairwise(number)}
    return steps in ({0}, {1}, {9})


def this_pc() -> list[bytes]:
    """The names of this PC and of its user, in small letters."""
    names = [getpass.getuser(), platform.node().split(".")[0]]
    if sys.platform == "darwin":
        for name in ("ComputerName", "LocalHostName"):
            found = subprocess.run(
                ["/usr/sbin/scutil", "--get", name], capture_output=True, encoding="utf-8"
            )
            names.append((found.stdout or "").strip())
    # These two name nobody, and stand in many files.
    kept = {name.lower() for name in names if len(name) >= 4} - {"root", "localhost"}
    return [name.encode() for name in sorted(kept)]


def private_words() -> list[bytes]:
    """What must not appear anywhere, known only on this PC."""
    words: list[bytes] = []
    if not os.environ.get("CI"):
        words += this_pc()
        found = subprocess.run(
            ["git", "rev-parse", "--git-path", "info/private-words"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        path = ROOT / found.stdout.strip()
        if path.exists():
            lines = path.read_text(encoding="utf-8").splitlines()
            words += [line.strip().lower().encode() for line in lines if line.strip()]
    return words


def scan(data: bytes, words: Sequence[bytes] = ()) -> Iterator[tuple[int, str]]:
    """Yield (line, kind) for everything in data that must not be published."""
    binary = b"\0" in data
    for number, line in enumerate(data.split(b"\n"), start=1):
        for kind, pattern in SECRETS.items():
            if pattern.search(line):
                yield number, kind
        if any(user.lower() not in EXAMPLE_USERS for user in USER_FOLDER.findall(line)):
            yield number, "Windows user name in a path"
        if any(user.lower() not in EXAMPLE_USERS for user in HOME_FOLDER.findall(line)):
            yield number, "Mac or Linux user name in a path"
        if CLAUDE_LINK.search(line):
            yield number, "link to a Claude session or project"
        if not all(map(PUBLIC_MAIL.fullmatch, MAIL.findall(line))):
            yield number, "mail address"
        if not binary and not all(map(is_example_id, DISCORD_ID.findall(line))):
            yield number, "number that looks like a Discord ID"
        # bytes.lower() changes ASCII only, as private_words() may not match other capitals.
        if any(word in line.lower() for word in words):
            yield number, "word that is private on this PC"


def load_reviewed() -> dict[str, str]:
    """The hashes of the pictures that were looked at."""
    return json.loads(REVIEWED.read_text(encoding="utf-8")) if REVIEWED.exists() else {}


def check(path: Path, name: str, words: Sequence[bytes], reviewed: dict[str, str]) -> Iterator[str]:
    """Yield what is wrong with one file; name is its path in the repository."""
    if PRIVATE_FILES.search(name):
        yield f"{name}: a private file"
    data = path.read_bytes()
    if any(word in name.lower().encode() for word in words):
        yield "a file name has a word that is private on this PC"
    for line, kind in scan(data, words):
        yield f"{name}:{line}: {kind}"
    if path.suffix.lower() in MEDIA and reviewed.get(name) != hashlib.sha256(data).hexdigest():
        yield f"{name}: look at the whole picture or video, then record it with --reviewed"


def git(*args: str) -> bytes:
    """The output of a git command."""
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=True).stdout


def check_people(words: Sequence[bytes]) -> Iterator[str]:
    """Yield what is wrong with the names and addresses that the next commit would publish."""
    for role in ("author", "committer"):
        for _, kind in scan(git("var", f"GIT_{role.upper()}_IDENT"), words):
            yield f"commit {role}: {kind}"


def check_pull_request(event: Path, words: Sequence[bytes]) -> Iterator[str]:
    """Yield what is wrong with a pull request; event is the file GitHub Actions describes it in."""
    pull = json.loads(event.read_text(encoding="utf-8"))["pull_request"]
    for part in ("title", "body"):
        for line, kind in scan((pull[part] or "").encode(), words):
            yield f"pull request {part}:{line}: {kind}"
    commits = git("rev-list", f"{pull['base']['sha']}..{pull['head']['sha']}").decode().split()
    for commit in commits:
        for part, form in (("author", "%an <%ae>"), ("committer", "%cn <%ce>"), ("message", "%B")):
            for line, kind in scan(git("show", "-s", f"--format={form}", commit), words):
                yield f"commit {commit[:7]} {part}:{line}: {kind}"


def record(names: Sequence[str]) -> None:
    """Record the hashes of pictures that were looked at."""
    reviewed = load_reviewed()
    for name in names:
        path = (ROOT / name).resolve()
        key = path.relative_to(ROOT).as_posix()
        reviewed[key] = hashlib.sha256(path.read_bytes()).hexdigest()
    kept = {key: value for key, value in sorted(reviewed.items()) if (ROOT / key).exists()}
    REVIEWED.write_text(json.dumps(kept, indent=2) + "\n", encoding="utf-8", newline="\n")


def main(argv: Sequence[str] | None = None) -> int:
    """Check the files, or record pictures; the exit code is 1 if there is a finding."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0] if __doc__ else None)
    parser.add_argument("--reviewed", action="store_true", help="record pictures you looked at")
    parser.add_argument("--message", action="store_true", help="the file is a commit message")
    parser.add_argument("--pull-request", action="store_true", help="the file is a GitHub event")
    parser.add_argument("files", nargs="*")
    args = parser.parse_args(argv)
    if args.reviewed:
        record(args.files)
        return 0

    words = private_words()
    problems: list[str] = []
    if args.message:
        for file in args.files:
            data = Path(file).read_bytes()
            problems += [f"commit message:{line}: {kind}" for line, kind in scan(data, words)]
        problems += check_people(words)
    elif args.pull_request:
        for file in args.files:
            problems += check_pull_request(Path(file), words)
    else:
        reviewed = load_reviewed()
        for file in args.files:
            path = Path(file)
            if path.is_file():
                name = path.resolve().relative_to(ROOT).as_posix()
                problems += check(path, name, words, reviewed)
    for problem in problems:
        print(problem, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
