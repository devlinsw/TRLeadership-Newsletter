"""Reader-card checks and editor CLI coverage. No network or AI calls."""

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from try_this import CARDS, check_issue  # noqa: E402


def card(name="meeting-agenda"):
    return (CARDS / f"{name}.md").read_text(encoding="utf-8")


def cli(*args):
    return subprocess.run([sys.executable, str(ROOT / "scripts/try_this.py"), *args],
                          capture_output=True, text=True)


@pytest.mark.parametrize("name", ["meeting-agenda", "public-notice", "event-checklist"])
def test_each_ready_to_copy_card(name):
    result = cli("card", name)
    assert result.returncode == 0
    assert result.stdout == card(name)
    assert check_issue(result.stdout) == []


def test_cli_checks_weekly_issue_without_modifying_it(tmp_path):
    issue = tmp_path / "week.md"
    draft = "# This Week in AI\n\n" + card() + "\n## Watch out for\n\n**Check:** other text.\n"
    issue.write_text(draft, encoding="utf-8")
    assert cli("check", issue).returncode == 0
    assert issue.read_text(encoding="utf-8") == draft


def test_missing_duplicate_or_example_only_section_fails():
    assert check_issue("No exercise")
    assert check_issue(card() + "\n" + card())
    assert check_issue("```md\n" + card() + "```")


def test_prompt_requires_quotes_and_placeholder():
    assert any("blockquote" in msg for msg in check_issue(card().replace("\n> ", "\n")))
    assert any("placeholder" in msg for msg in check_issue(card().replace("[", "{").replace("]", "}")))


def test_missing_field_is_not_taken_from_another_section():
    text = card().split("**Access:**")[0] + "## Footer\n**Access:** elsewhere\n"
    assert "Missing or empty field: Access." in check_issue(text)


def test_cli_reports_invalid_issue(tmp_path):
    issue = tmp_path / "missing-section.md"
    issue.write_text("# Newsletter\n", encoding="utf-8")
    result = cli("check", issue)
    assert result.returncode == 1 and "found 0" in result.stderr
