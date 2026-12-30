"""Tests for the check of commit messages and issues.

The script is loaded from scripts/ by path. Each test writes issue files to a temporary folder
and reads the problems found.
"""

import importlib.util
from pathlib import Path

import pytest

_spec = importlib.util.spec_from_file_location(
    "check_writing", Path(__file__).parents[2] / "scripts" / "check_writing.py"
)
assert _spec and _spec.loader
check_writing = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check_writing)

ISSUE = """---
id: 1
title: Detect the crop area automatically
type: feature
area: processing
status: done
created: 2026-12-13
---

Find the crop rectangle.

## Changes

- Add `pyrecslot detect-crop`
"""


@pytest.fixture
def issues(tmp_path: Path) -> Path:
    """A folder with one valid issue and a README without a table."""
    (tmp_path / "0001-crop-area.md").write_text(ISSUE, encoding="utf-8")
    (tmp_path / "README.md").write_text(
        "# Issues\n\n<!-- issues:start -->\n<!-- issues:end -->\n", encoding="utf-8"
    )
    return tmp_path


@pytest.mark.parametrize(
    "message",
    [
        "✨ Add a window picker\n\nRefs: .issues/0001\n",
        "🔖 Release v1.2.3 [skip ci]\n\n# Notes\n",
        "⬆️ Bump the docs group\n\nBumps #1.\n",
    ],
)
def test_valid_messages(issues: Path, message: str) -> None:
    """Checks: messages in the required form, a release and an update of Dependabot.
    Expected: no problem is found.
    """
    assert list(check_writing.check_message(message, issues)) == []


@pytest.mark.parametrize(
    ("message", "problem"),
    [
        ("Add a picker\n\nRefs: .issues/0001", "gitmoji"),
        ("✨ Say that it records\n\nRefs: .issues/0001", "imperative verb"),
        ("✨ Added a picker\n\nRefs: .issues/0001", "imperative verb"),
        ("✨ Add a picker.\n\nRefs: .issues/0001", "period"),
        ("✨ Add a picker (#12)\n\nRefs: .issues/0001", "number"),
        (f"✨ Add {'x' * 80}\n\nRefs: .issues/0001", "72 characters"),
        ("✨ Add a picker, as requested\n\nRefs: .issues/0001", "wording"),
        ("✨ Add your picker\n\nRefs: .issues/0001", "wording"),
        ("✨ Add a picker", "body"),
        ("✨ Add a picker\n\nThe list was too long.\n\nRefs: .issues/0001", "body"),
        ("✨ Add a picker\n\nRefs: .issues/0001\n\nReviewed-by: A", "body"),
        ("✨ Add a picker\n\nRefs: .issues/0009", "does not exist"),
    ],
)
def test_invalid_messages(issues: Path, message: str, problem: str) -> None:
    """Checks: messages that break one rule each.
    Expected: the rule is named.
    """
    assert any(problem in found for found in check_writing.check_message(message, issues))


@pytest.mark.parametrize(
    ("old", "new", "problem"),
    [
        ("type: feature", "type: enhancement", "type is not one of"),
        ("area: processing", "area: other", "area is not one of"),
        ("title: Detect", "title: Notice", "title"),
        ("id: 1", "id: 2", "number of the file name"),
        ("## Changes", "## Notes", "sections"),
        ("status: done", "status: open", "open tasks"),
        ("- Add", "- [ ] Add", "open tasks"),
        ("Find the crop rectangle.", "We don't find it.", "wording"),
        ("Find the crop rectangle.", "The crop isn't found.", "wording"),
        ("Find the crop rectangle.", "The user asked for a crop.", "wording"),
        ("created: ", "date: ", "front matter"),
    ],
)
def test_invalid_issues(issues: Path, old: str, new: str, problem: str) -> None:
    """Checks: issues that break one rule each.
    Expected: the rule is named.
    """
    path = issues / "0001-crop-area.md"
    path.write_text(ISSUE.replace(old, new), encoding="utf-8")
    assert any(problem in rule for _, rule in check_writing.check_issue(path))


def test_quoted_text_is_not_checked(issues: Path) -> None:
    """Checks: a command and a message of the program with words that are not allowed.
    Expected: no problem is found, as they are quotations.
    """
    path = issues / "0001-crop-area.md"
    path.write_text(ISSUE + '- Show "Do you want to stop?" and `just`\n', encoding="utf-8")
    assert list(check_writing.check_issue(path)) == []


def test_outdated_table(issues: Path) -> None:
    """Checks: the README before and after the table is generated.
    Expected: only the README without a current table is a problem.
    """
    assert len(list(check_writing.check_issues(issues))) == 1
    text = check_writing.updated_readme(issues)
    (issues / "README.md").write_text(text, encoding="utf-8")
    assert "| [0001](0001-crop-area.md) | Detect the crop area automatically |" in text
    assert list(check_writing.check_issues(issues)) == []


def test_emoji_have_a_section_in_the_release_notes() -> None:
    """Checks: the emoji that a commit may use and the headings of the release notes.
    Expected: every emoji has one heading, and every heading an emoji.
    """
    template = Path(__file__).parents[2] / ".github" / "release-notes-template.hbs"
    lines = template.read_text(encoding="utf-8").splitlines()
    headings = [line.split()[1] for line in lines if line.startswith("## ")]
    assert sorted(headings) == sorted(check_writing.GITMOJI)
