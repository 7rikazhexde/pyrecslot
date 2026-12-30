"""Tests for the script that keeps ARCHITECTURE.md and its picture the same as the code.

The script is loaded from scripts/ by path. The tests of the whole script use a small
repository in a temporary folder.
"""

import importlib.util
import re
import subprocess
from itertools import pairwise
from pathlib import Path

import pytest

_spec = importlib.util.spec_from_file_location(
    "update_architecture", Path(__file__).parents[2] / "scripts" / "update_architecture.py"
)
assert _spec and _spec.loader
update_architecture = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(update_architecture)

MARKERS = "".join(
    f"<!-- begin: {name} -->\n<!-- end: {name} -->\n" for name in ("picture", "source", "tests")
)


ROLES = """
[source]
"cropping/crop.py" = { en = "Crops", ja = "クロップする", system = "Windows and Linux" }
[tests]
"conftest.py" = { en = "Setup", ja = "準備" }
"""


def git(root: Path, *args: str) -> None:
    """Run Git in a folder."""
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    """A repository with all folders of the picture, whose documents are up to date."""
    files = {
        "src/pyrecslot/cropping/crop.py": '"""Crop."""\n',
        "tests/conftest.py": "",
        "tests/cropping/test_crop.py": "",
        "scripts/architecture.toml": ROLES,
        "ARCHITECTURE.md": f"# By hand\n\n{MARKERS}",
        "ARCHITECTURE.ja.md": f"# By hand\n\n{MARKERS}",
        **{f"src/pyrecslot/{name}/__init__.py": "" for name in update_architecture.BOXES},
    }
    for name, text in files.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text, encoding="utf-8")
    git(tmp_path, "init", "-q")
    git(tmp_path, "add", ".")
    assert update_architecture.main([], tmp_path) == 1
    return tmp_path


def document(root: Path) -> str:
    """The text of the document."""
    return (root / "ARCHITECTURE.md").read_text(encoding="utf-8")


def picture(root: Path) -> str:
    """A part of the English picture for a light page. Each part holds the whole drawing."""
    return (root / "docs/assets/img/folders/recording-en-light.svg").read_text(encoding="utf-8")


def describe(root: Path, line: str) -> None:
    """Add a line for a source file."""
    path = root / "scripts/architecture.toml"
    text = path.read_text(encoding="utf-8").replace("[source]\n", f"[source]\n{line}\n")
    path.write_text(text, encoding="utf-8")


def test_document_that_matches(repository: Path) -> None:
    """Checks: a second run without a change in the code.
    Expected: exit code 0, both languages with the file and its system, links to the source file
    and to the test file, a link from the test to the line of the source, only the source folder
    open, and the text by hand kept.
    """
    assert update_architecture.main([], repository) == 0
    assert document(repository).startswith("# By hand\n")
    file = 'id="user-content-source-cropping-crop.py" href="src/pyrecslot/cropping/crop.py"'
    start = f"── <a {file}>crop.py</a>      # "
    assert f"{start}Crops (Windows and Linux only)</pre>" in document(repository)
    japanese = (repository / "ARCHITECTURE.ja.md").read_text(encoding="utf-8")
    assert f"{start}クロップする（Windows と Linux のみ）</pre>" in japanese
    opened = '<details id="user-content-source-cropping" open>'
    assert f"{opened}\n<summary><b>cropping</b>" in japanese
    assert "<details>\n<summary><b>cropping</b>" in japanese
    link = '<a href="#user-content-source-cropping-crop.py">crop.py</a>'
    test = '── <a href="tests/cropping/test_crop.py">test_crop.py</a>  # '
    assert f"{test}{link} のテスト</pre>" in japanese
    assert f"{test}Tests {link}</pre>" in document(repository)


def test_links_of_the_documents() -> None:
    """Checks: all links in the picture and the trees of the real documents.
    Expected: each leads to a folder or a line of the same document, or to a file of the
    repository. The images of the picture are there.
    """
    for name in update_architecture.DOCUMENTS.values():
        text = (update_architecture.ROOT / name).read_text(encoding="utf-8")
        text = text.partition("<!-- begin: picture -->")[2]
        ids = re.findall(r'id="([^"]+)"', text)
        links = re.findall(r'href="([^"]+)"', text)
        files = {link for link in links if not link.startswith("#")}
        assert {link[1:] for link in links if link.startswith("#")} <= set(ids)
        root = update_architecture.ROOT
        sources = update_architecture.tracked(root, "src/pyrecslot")
        assert len(ids) == len(set(ids)) == len(sources) + len(update_architecture.BOXES) + 1
        images = re.findall(r'(?:src|srcset)="([^"]+)"', text)
        boxes = len(update_architecture.BOXES)
        assert len(images) == 2 * (sum(map(len, update_architecture.parts())) + boxes)
        assert links.count(f"#{update_architecture.PICTURE_ID}") == boxes
        assert all((root / image).is_file() for image in images)
        assert files == {*sources, *update_architecture.tracked(root, "tests")}


def test_folder_title() -> None:
    """Checks: the heading of a folder in both languages, with and without the icon.
    Expected: the icon follows the name, and the last word in Japanese does not break.
    """
    title = update_architecture.folder_title
    assert title("gui", ": the window", "ICON") == "<b>gui</b>:ICON the window"
    assert title("gui", ": the window", "") == "<b>gui</b>: the window"
    assert title("gui", "（表示と質問）", "ICON") == "<b>gui</b>ICON（表示と質&#8288;問）"
    assert title("gui", "（答えるボット）", "") == "<b>gui</b>（答えるボ&#8288;ッ&#8288;ト）"


def test_new_file_and_import(repository: Path) -> None:
    """Checks: a new file that imports from another folder, first with --check.
    Expected: --check reports it and writes nothing; a normal run adds the file and the arrow.
    """
    new = repository / "src/pyrecslot/recording/new.py"
    new.write_text("from ..cropping import crop\n", encoding="utf-8")
    describe(repository, '"recording/new.py" = { en = "New", ja = "新しい" }')
    git(repository, "add", ".")
    old = document(repository), picture(repository)
    assert update_architecture.main(["--check"], repository) == 1
    assert (document(repository), picture(repository)) == old
    assert update_architecture.main([], repository) == 1
    assert "new.py</a>       # New</pre>" in document(repository)
    assert "area to keep" not in old[1] and "area to keep" in picture(repository)


@pytest.mark.parametrize(
    "path", ["src/pyrecslot/recording/new.py", "tests/recording/test_other.py", "tests/helper.py"]
)
def test_file_without_description(
    repository: Path, path: str, capsys: pytest.CaptureFixture[str]
) -> None:
    """Checks: a new source file, a test without a source file, and a helper of the tests.
    Expected: exit code 1, a message that names the file, and nothing written.
    """
    old = document(repository)
    (repository / path).parent.mkdir(exist_ok=True)
    (repository / path).touch()
    git(repository, "add", ".")
    assert update_architecture.main([], repository) == 1
    assert path.removeprefix("src/pyrecslot/").removeprefix("tests/") in capsys.readouterr().out
    assert document(repository) == old


def test_empty_description(repository: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Checks: a file whose Japanese description is empty.
    Expected: exit code 1 and a message that names it.
    """
    (repository / "src/pyrecslot/recording/new.py").touch()
    describe(repository, '"recording/new.py" = { en = "New", ja = "" }')
    git(repository, "add", ".")
    assert update_architecture.main([], repository) == 1
    assert "needs en and ja for recording/new.py" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("path", "source", "needed"),
    [
        ("gui/__init__.py", '"""Only words."""\n', False),
        ("gui/__init__.py", '"""Words."""\ndef main(): ...\n', True),
        ("gui/app.py", "", True),
    ],
)
def test_needs_role(path: str, source: str, needed: bool) -> None:
    """Checks: an ``__init__.py`` with and without code, and another file.
    Expected: only an ``__init__.py`` without code needs no description.
    """
    assert update_architecture.needs_role(path, source) is needed


def test_tree_with_a_folder_inside() -> None:
    """Checks: a folder with another one in it, before its last file.
    Expected: the files inside are indented below it, and all descriptions start in one column
    of the page, where the links do not show. Each link has the whole path of its file.
    """
    role = update_architecture.Role("Words", "説明")
    files = {"a.py": role, "assets/icon.png": role, "assets/icon.ico": role, "b.py": role}
    drawn = update_architecture.tree("tests/gui", files, "en")
    assert re.sub("</?a[^>]*>", "", drawn).splitlines() == [
        "<pre>tests/gui/",
        "├── a.py          # Words",
        "├── assets/",
        "│   ├── icon.png  # Words",
        "│   └── icon.ico  # Words",
        "└── b.py          # Words</pre>",
    ]
    links = re.findall('href="([^"]+)"', drawn)
    assert links == [f"tests/gui/{path}" for path in files]


def test_tree_with_special_characters() -> None:
    """Checks: a description with characters that mean something in HTML.
    Expected: they are escaped, so that the page shows them as they are.
    """
    files = {"a.py": update_architecture.Role("a < b & c", "説明")}
    assert "# a &lt; b &amp; c</pre>" in update_architecture.tree("tests", files, "en")


def test_new_folder_of_tests(repository: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Checks: a described test in a folder without a heading.
    Expected: exit code 1 and a message that names the folder.
    """
    (repository / "tests/other").mkdir()
    (repository / "tests/other/test_x.py").touch()
    roles = repository / "scripts/architecture.toml"
    roles.write_text(ROLES + '"other/test_x.py" = { en = "X", ja = "X" }\n', encoding="utf-8")
    git(repository, "add", ".")
    assert update_architecture.main([], repository) == 1
    assert "no entry for tests/other" in capsys.readouterr().out


def test_new_folder(repository: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Checks: a folder that has no place in the picture yet.
    Expected: exit code 1 and a message that names it and the tables to fill in.
    """
    (repository / "src/pyrecslot/editing").mkdir()
    (repository / "src/pyrecslot/editing/__init__.py").touch()
    git(repository, "add", ".")
    assert update_architecture.main([], repository) == 1
    message = capsys.readouterr().out
    assert "editing" in message and "BOXES" in message


def test_deleted_file(repository: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Checks: a file removed from the repository, with its test.
    Expected: its description must go too; then it leaves the document.
    """
    (repository / "src/pyrecslot/cropping/crop.py").unlink()
    (repository / "tests/cropping/test_crop.py").unlink()
    git(repository, "add", ".")
    assert update_architecture.main([], repository) == 1
    assert "need no line: cropping/crop.py" in capsys.readouterr().out
    roles = repository / "scripts/architecture.toml"
    kept = [x for x in ROLES.splitlines(keepends=True) if "crop.py" not in x]
    roles.write_text("".join(kept), encoding="utf-8")
    assert update_architecture.main([], repository) == 1
    assert "crop.py" not in document(repository)


def test_file_git_does_not_know(repository: Path) -> None:
    """Checks: a file that was not added to Git.
    Expected: the document stays, as CI would not see the file.
    """
    (repository / "src/pyrecslot/draft.py").write_text('"""Draft."""\n', encoding="utf-8")
    assert update_architecture.main([], repository) == 0


def test_missing_marker(repository: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Checks: a document without one of the markers.
    Expected: exit code 1, a message that names the marker, and nothing written.
    """
    text = document(repository).replace("<!-- end: tests -->", "")
    (repository / "ARCHITECTURE.md").write_text(text, encoding="utf-8")
    assert update_architecture.main([], repository) == 1
    assert "<!-- end: tests -->" in capsys.readouterr().out
    assert document(repository) == text


@pytest.mark.parametrize(
    ("line", "found"),
    [
        ("from ..cropping import crop", {"cropping"}),
        ("from .. import cropping", {"cropping"}),
        ("from pyrecslot.cropping.crop import run", {"cropping"}),
        ("import pyrecslot.cropping.crop", {"cropping"}),
        ("def f():\n    from ..cropping.crop import run", {"cropping"}),
        ("from . import other", set()),
        ("from ..clock import now", set()),
        ("import json", set()),
    ],
)
def test_imports(line: str, found: set[str]) -> None:
    """Checks: the ways to import, from a file in the folder ``recording``.
    Expected: only other folders of pyrecslot count, also for an import inside a function.
    """
    sources = {"recording/a.py": line, "cropping/crop.py": "", "clock.py": ""}
    assert update_architecture.folder_uses(sources)["recording"] == found


def test_import_in_a_package_file() -> None:
    """Checks: relative imports in an ``__init__.py``.
    Expected: ``..`` starts from the package itself, so the other folder is found.
    """
    sources = {
        "recording/__init__.py": "from . import a\nfrom ..cropping import crop",
        "cropping/crop.py": "",
    }
    assert update_architecture.folder_uses(sources)["recording"] == {"cropping"}


def uses_with(**found: set[str]) -> dict[str, set[str]]:
    """What the folders use: nothing, except for those in ``found``."""
    return {name: found.get(name, set()) for name in update_architecture.BOXES}


def test_arrow_directions() -> None:
    """Checks: two folders side by side that use each other, and what each arrow says.
    Expected: the arrow to the right is the lower one, as is its text; the other is above.
    """
    uses = uses_with(reservation={"discord"}, discord={"reservation"})
    drawn = list(update_architecture.arrows(uses, "en"))
    assert drawn[0].startswith('<path d="M535 185L646 185"') and "notify" in drawn[1]
    assert drawn[2].startswith('<path d="M646 167L535 167"') and "read state" in drawn[3]
    labels = update_architecture.LABELS
    assert labels["reservation", "discord"].y > 185 > 167 > labels["discord", "reservation"].y


def test_every_pair_has_a_line() -> None:
    """Checks: all folders below using each other.
    Expected: an arrow for each direction of each pair, so that no import can go missing.
    """
    parts = set(update_architecture.BOXES) - set(update_architecture.ENTRIES)
    uses = uses_with(**{name: parts - {name} for name in parts})
    drawn = [x for x in update_architecture.arrows(uses, "ja") if x.startswith("<path")]
    assert len(drawn) == len(parts) * (len(parts) - 1)


def test_note_of_the_entries() -> None:
    """Checks: ``gui`` and ``cli`` using all folders below, then ``cli`` all but one.
    Expected: the picture says so, with the name of the folder left out.
    """
    parts = set(update_architecture.BOXES) - set(update_architecture.ENTRIES)
    every = uses_with(gui=parts, cli=parts)
    some = uses_with(gui=parts, cli=parts - {"discord"})
    assert update_architecture.entry_note(every, "en") == "both use everything below"
    assert update_architecture.entry_note(some, "en") == "cli: all but discord"
    assert update_architecture.entry_note(some, "ja") == "cli は discord 以外を使う"


def test_parts_of_the_picture() -> None:
    """Checks: where the picture is cut.
    Expected: each row is as wide as the picture, each box is a piece of its own, and no other
    piece leads anywhere. The pieces cover the picture, but for the space above the first boxes.
    """
    rows = update_architecture.parts()
    for row in rows:
        assert row[0].x == 0 and row[-1].x + row[-1].width == update_architecture.SIZE[0]
        assert all(one.x + one.width == two.x for one, two in pairwise(row))
        assert len({part.y + part.height for part in row}) == 1
    assert all(one[0].y + one[0].height == two[0].y for one, two in pairwise(rows))
    assert rows[0][0].y == 0
    assert rows[-1][0].y + rows[-1][0].height == update_architecture.SIZE[1]
    links = {part.folder: part[1:5] for row in rows for part in row if part.folder}
    assert links == {name: box[:4] for name, box in update_architecture.BOXES.items()}


def test_links_of_the_picture() -> None:
    """Checks: the text that puts the pieces together.
    Expected: a link around each box only, no row wider than the page, and the picture described.
    """
    text = update_architecture.linked_picture("en")
    links = re.findall('<a href="#([^"]+)"><picture>', text)
    assert sorted(links) == sorted(map(update_architecture.anchor, update_architecture.BOXES))
    for row in text.splitlines()[1:-1]:
        assert 99.9 < sum(map(float, re.findall(r'width="([\d.]+)%"', row))) <= 100
    assert text.count(f'alt="{update_architecture.PICTURE_WORDS["en"]}"') == 1


def test_piece_of_the_picture() -> None:
    """Checks: one piece of a picture.
    Expected: only the size at the start changes, so that the pieces fit together.
    """
    whole = update_architecture.picture(uses_with(), "en", "light")
    piece = update_architecture.cut(whole, update_architecture.Part("rest-1", 0, 60, 860, 74))
    assert 'viewBox="0 60 860 74" width="860" height="74"' in piece.partition("\n")[0]
    assert piece.partition("\n")[2] == whole.partition("\n")[2]


def test_folder_that_uses_an_entry() -> None:
    """Checks: a folder below that uses ``cli``.
    Expected: an error that names both, as the picture could not show it.
    """
    with pytest.raises(ValueError, match="console uses cli"):
        update_architecture.picture(uses_with(console={"cli"}), "en", "light")
