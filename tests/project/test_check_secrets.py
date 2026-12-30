"""Tests for the check that keeps secrets and personal data out of commits.

All values are made up here.
"""

import importlib.util
import json
import subprocess
from pathlib import Path

import pytest

_spec = importlib.util.spec_from_file_location(
    "check_secrets", Path(__file__).parents[2] / "scripts" / "check_secrets.py"
)
assert _spec and _spec.loader
check_secrets = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check_secrets)

# Put together at run time, so that this file passes the check itself.
TOKEN = "M" + "a1" * 12 + "." + "Gx" * 3 + "." + "b2" * 19
WEBHOOK = "https://discord.com/api/" + "webhooks/" + "1029384756" * 2 + "/" + "c3" * 34
USER_ID = "40718" + "2956301847"[::-1] + "26"
CLAUDE = "https://claude" + ".ai/"
MAIL = "hanako.test" + "@" + "mailbox-made-up.jp"


def kinds(text: str, words: tuple[bytes, ...] = ()) -> list[str]:
    """The kinds of findings in ``text``."""
    return [kind for _, kind in check_secrets.scan(text.encode(), words)]


@pytest.mark.parametrize(
    "text",
    [
        TOKEN,
        f'token = "{TOKEN}"',
        WEBHOOK,
        f'user_id = "{USER_ID}"',
        f"<@{USER_ID}>",
        "pypi-" + "A" * 60,
        "ghp_" + "a" * 36,
        "C:" + "\\Users\\taro\\Videos",
        "C:" + "\\\\Users\\\\taro\\\\Videos",
        "c:/us" + "ers/taro/x",
    ],
)
def test_found(text: str) -> None:
    """Checks: a bot token, a webhook URL, a user ID (in a setting and as a mention), PyPI and
        GitHub tokens, and Windows user paths written three ways.
    Expected: each text is reported.
    Notes: the secrets are put together at run time, so this file passes the check itself.
    """
    assert kinds(text)


@pytest.mark.parametrize(
    "text",
    [
        "123456789012345678",
        "999999999999999999",
        "C:\\Users\\<name>\\Videos",
        "%USERPROFILE%\\Videos",
        "https://discord.com/api/webhooks/****/****",
        "PYRECSLOT_DISCORD_BOT_TOKEN",
        "sha256:" + "0123456789abcdef" * 4,
    ],
)
def test_allowed(text: str) -> None:
    """Checks: 18-digit numbers that are not IDs, a placeholder user name, %USERPROFILE%, a masked
        webhook, the token's variable name, and a hash.
    Expected: nothing is reported.
    """
    assert kinds(text) == []


@pytest.mark.parametrize(
    ("text", "kind"),
    [
        (CLAUDE + "code/session" + "_01MadeUp", "link to a Claude session or project"),
        (
            CLAUDE + "code/project/" + "chan_01MadeUp?thread=x",
            "link to a Claude session or project",
        ),
        (CLAUDE + "chat/00000000-made-up", "link to a Claude session or project"),
        ("see session" + "_01" + "MadeUp" * 4, "link to a Claude session or project"),
        ("Claude-Ses" + "sion: x", "link to a Claude session or project"),
        (MAIL, "mail address"),
        (f"Co-authored-by: Hanako <{MAIL}>", "mail address"),
        (f"noreply@github.com, {MAIL}", "mail address"),
        ("/Us" + "ers/hanako/Movies", "Mac or Linux user name in a path"),
        ("/ho" + "me/hanako", "Mac or Linux user name in a path"),
        ("PATH=/usr/bin:" + "/ho" + "me/hanako/bin", "Mac or Linux user name in a path"),
        ("/c/Us" + "ers/hanako/Videos", "Mac or Linux user name in a path"),
        ("/mnt/c/Us" + "ers/hanako/Videos", "Mac or Linux user name in a path"),
        ("/Us" + "ers/me/x and /Us" + "ers/hanako/x", "Mac or Linux user name in a path"),
        ("C:/Us" + "ers/hanako/x", "Windows user name in a path"),
    ],
)
def test_found_once_and_named(text: str, kind: str) -> None:
    """Checks: links to pages of Claude, a bare ID and the line Claude adds; a mail address alone,
        in a trailer and next to a public one; home folders of Mac, Linux, Git Bash and WSL.
    Expected: one finding each, of the right kind.
    """
    assert kinds(text) == [kind]


@pytest.mark.parametrize(
    "text",
    [
        "[Claude Code](https://claude.com/claude-code)",
        "https://claude.ai/",
        '<!-- claude-projects-attribution: {"github_login":"someone"} -->',
        "Co-Authored-By: Claude <noreply@anthropic.com>",
        "1234567+someone@users.noreply.github.com",
        "41898282+github-actions[bot]@users.noreply.github.com",
        "semantic-release-bot <semantic-release-bot@martynus.net>",
        "Signed-off-by: dependabot[bot] <support@github.com>",
        "git@github.com:someone/pyrecslot.git",
        "someone@example.com",
        "npx semantic-release@25.0.3",
        "/Users/<name>/Movies",
        "/Users/$USER/Movies",
        "$HOME/Movies",
        "~/Movies",
        "/home/runner/work",
        "https://example.com/home/page",
    ],
)
def test_public_links_addresses_and_folders(text: str) -> None:
    """Checks: public pages of Claude, its comment that holds no link, noreply addresses,
        those of the release tool, Dependabot and git, an example address, a package
        version, and home folders without a real name.
    Expected: nothing is reported.
    """
    assert kinds(text) == []


def test_a_file_link() -> None:
    """Checks: a file:// link to a home folder of a Mac.
    Expected: the user name is reported.
    """
    assert "Mac or Linux user name in a path" in kinds("file:///Us" + "ers/hanako/x.mp4")


@pytest.mark.parametrize(
    ("host", "names"),
    [
        ("Made-Up-PC", [b"made-up-pc"]),
        ("made-up.local", [b"made-up"]),
        ("localhost", []),
        ("pc", []),
    ],
)
def test_the_name_of_this_pc(
    host: str, names: list[bytes], monkeypatch: pytest.MonkeyPatch
) -> None:
    """Checks: the words of this PC, with a PC name, one with a domain, a general and a short one.
    Expected: only the real names are words to stop, without the domain; in CI there are none.
    """
    monkeypatch.delenv("CI", raising=False)
    monkeypatch.setattr(check_secrets.sys, "platform", "linux")
    monkeypatch.setattr(check_secrets.getpass, "getuser", lambda: "root")
    monkeypatch.setattr(check_secrets.platform, "node", lambda: host)
    assert check_secrets.this_pc() == names
    monkeypatch.setenv("CI", "true")
    assert check_secrets.private_words() == []


def test_the_names_of_a_mac(monkeypatch: pytest.MonkeyPatch) -> None:
    """Checks: a Mac whose name in the settings differs from the one in the network.
    Expected: both are words to stop.
    """
    said = {"ComputerName": "Hanako\u306eMac\n", "LocalHostName": "Hanako-Mac\n"}

    def run(command: list[str], **_: object) -> subprocess.CompletedProcess[str]:
        return subprocess.CompletedProcess(command, 0, stdout=said[command[-1]])

    monkeypatch.setattr(check_secrets.sys, "platform", "darwin")
    monkeypatch.setattr(check_secrets.getpass, "getuser", lambda: "hanako")
    monkeypatch.setattr(check_secrets.platform, "node", lambda: "Hanako-Mac.local")
    monkeypatch.setattr(check_secrets.subprocess, "run", run)
    assert set(check_secrets.this_pc()) == {b"hanako", b"hanako-mac", "hanako\u306emac".encode()}


def make_repository(folder: Path, mail: str, message: str) -> str:
    """A repository with an empty first commit, then one with this author and message; its hash."""

    def git(*args: str) -> str:
        done = subprocess.run(
            ["git", *args], cwd=folder, capture_output=True, text=True, check=True
        )
        return done.stdout.strip()

    git("init", "-q")
    git("config", "user.name", "Someone")
    git("config", "commit.gpgsign", "false")
    git("config", "user.email", "someone@example.com")
    git("commit", "-q", "--allow-empty", "-m", "first")
    git("config", "user.email", mail)
    git("commit", "-q", "--allow-empty", "-m", message)
    return git("rev-parse", "HEAD")


@pytest.fixture
def no_git_settings(monkeypatch: pytest.MonkeyPatch) -> None:
    """Only the settings of the test's own repository count, also when a hook runs the tests."""
    for role in ("AUTHOR", "COMMITTER"):
        monkeypatch.delenv(f"GIT_{role}_NAME", raising=False)
        monkeypatch.delenv(f"GIT_{role}_EMAIL", raising=False)
    for name in ("GIT_DIR", "GIT_INDEX_FILE", "GIT_WORK_TREE"):
        monkeypatch.delenv(name, raising=False)


@pytest.mark.parametrize(("mail", "code"), [(MAIL, 1), ("1+x@users.noreply.github.com", 0)])
@pytest.mark.usefixtures("no_git_settings")
def test_the_author_of_the_commit(
    mail: str,
    code: int,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Checks: a harmless commit message, with a private and with a noreply address set in Git.
    Expected: the private address stops the commit without being shown; the noreply one passes.
    """
    make_repository(tmp_path, mail, "second")
    monkeypatch.setattr(check_secrets, "ROOT", tmp_path)
    monkeypatch.setattr(check_secrets, "private_words", list)
    file = tmp_path / "message.txt"
    file.write_text("Fix a typo", encoding="utf-8")
    assert check_secrets.main(["--message", str(file)]) == code
    shown = capsys.readouterr()
    assert MAIL not in shown.out + shown.err
    assert ("commit author: mail address" in shown.err) is bool(code)


@pytest.mark.usefixtures("no_git_settings")
def test_a_pull_request(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Checks: a pull request with a link to Claude in its text and a mail address in the author and
        a trailer of its commit; then one without text and with a harmless commit.
    Expected: each place is named and no value is shown; the harmless one passes.
    """
    monkeypatch.setattr(check_secrets, "ROOT", tmp_path)
    monkeypatch.setattr(check_secrets, "private_words", list)
    event = tmp_path / "event.json"

    def result(body: str | None, head: str) -> int:
        pull = {"title": "T", "body": body, "base": {"sha": f"{head}~1"}, "head": {"sha": head}}
        event.write_text(json.dumps({"pull_request": pull}), encoding="utf-8")
        return check_secrets.main(["--pull-request", str(event)])

    link = CLAUDE + "code/session" + "_01MadeUp"
    head = make_repository(tmp_path, MAIL, f"second\n\nCo-authored-by: Hanako <{MAIL}>")
    assert result(f"Text\n{link}", head) == 1
    shown = capsys.readouterr()
    assert shown.err.splitlines() == [
        "pull request body:2: link to a Claude session or project",
        f"commit {head[:7]} author:1: mail address",
        f"commit {head[:7]} committer:1: mail address",
        f"commit {head[:7]} message:3: mail address",
    ]
    head = make_repository(tmp_path, "1+x@users.noreply.github.com", "second")
    assert result(None, head) == 0


def test_found_inside_a_picture() -> None:
    """Checks: a PNG whose bytes hold a token and a user path.
    Expected: both are found.
    """
    data = b"\x89PNG\0" + TOKEN.encode() + b"\0" + b"C:" + b"\\Users\\taro\\x"
    assert len(list(check_secrets.scan(data))) == 2


def test_words_known_only_here() -> None:
    """Checks: a word from .git/info/private-words in other letter case.
    Expected: it is reported.
    """
    assert kinds("a Private-Folder here", (b"private-folder",))


def test_the_value_is_never_printed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Checks: main on a file and on a commit message that hold a token, a webhook and a user ID,
        with a private word in the file name.
    Expected: exit code 1, and the output names the line and the kind but holds none of the values.
    Notes: CI logs are public.
    """
    monkeypatch.setattr(check_secrets, "ROOT", tmp_path)
    monkeypatch.setattr(check_secrets, "REVIEWED", tmp_path / "reviewed.json")
    monkeypatch.setattr(check_secrets, "private_words", lambda: [b"hidden-name"])
    monkeypatch.setattr(check_secrets, "check_people", lambda words: [])
    file = tmp_path / "hidden-name.txt"
    file.write_text(f"{TOKEN}\n{WEBHOOK}\n{USER_ID}\n", encoding="utf-8")
    assert check_secrets.main([str(file)]) == 1
    assert check_secrets.main(["--message", str(file)]) == 1
    shown = capsys.readouterr()
    for secret in (TOKEN, WEBHOOK, USER_ID):
        assert secret not in shown.out + shown.err
    assert "commit message:1: Discord bot token" in shown.err


@pytest.mark.parametrize(
    ("name", "private"),
    [
        ("config.toml", True),
        ("docs/config.toml.bak", True),
        ("run.log", True),
        (".env", True),
        ("WORKLOG.md", True),
        ("pyproject.toml", False),
        ("docs/src/content/docs/gui/log.md", False),
    ],
)
def test_private_files(name: str, private: bool) -> None:
    """Checks: file names: config.toml, its backup, a log, .env, WORKLOG.md, pyproject.toml and a
        docs page about the log.
    Expected: only pyrecslot's and this PC's own files are private.
    """
    assert bool(check_secrets.PRIVATE_FILES.search(name)) is private


def test_a_picture_must_be_looked_at(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Checks: a picture before and after --reviewed, and after it is taken again.
    Expected: refused, then passed with its hash recorded, then refused again once its bytes change.
    """
    monkeypatch.setattr(check_secrets, "ROOT", tmp_path)
    monkeypatch.setattr(check_secrets, "REVIEWED", tmp_path / "reviewed.json")
    monkeypatch.setattr(check_secrets, "private_words", list)
    picture = tmp_path / "shot.png"
    picture.write_bytes(b"\x89PNG one")
    assert check_secrets.main([str(picture)]) == 1
    assert check_secrets.main(["--reviewed", str(picture)]) == 0
    assert list(json.loads((tmp_path / "reviewed.json").read_text())) == ["shot.png"]
    assert check_secrets.main([str(picture)]) == 0
    picture.write_bytes(b"\x89PNG two")  # taken again
    assert check_secrets.main([str(picture)]) == 1
