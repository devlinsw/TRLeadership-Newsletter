"""Offline acceptance tests. Story copy below is synthetic, not actual news."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from curate import render_report
from editorial import main, validate_issue


def story(i, source="https://publisher.invalid-for-fixture.org/notes"):
    return f"""### Workflow change {i}

**What happened:** A fictional supplier changed how draft notes are marked.

**Why it matters:** Office staff may spot unreviewed notes sooner.

**What to do:** Check the label on a fictional meeting note.

**Source:** [Fixture only]({source})

"""


def draft(n=3, **kwargs):
    return ("# Example\n\n## Stories that matter\n\n"
            + "".join(story(i, **kwargs) for i in range(n))
            + "## Try this\n\nPractise with fictional notes.\n")


@pytest.mark.parametrize("n", [3, 4, 5])
def test_valid_range(n):
    text = draft(n) + "\n## Further reading\n\n### Optional context\n"
    assert validate_issue(text) == []


@pytest.mark.parametrize("n", [0, 2, 6])
def test_rejects_main_story_count(n):
    assert any("3–5" in e for e in validate_issue(draft(n)))


@pytest.mark.parametrize("label", ["What happened:", "Why it matters:", "What to do:", "Source:"])
def test_missing_or_empty_field(label):
    assert validate_issue(draft().replace(f"**{label}**", "", 1))
    text = draft().splitlines()
    target = next(i for i, line in enumerate(text) if line.startswith(f"**{label}**"))
    text[target] = f"**{label}**"
    assert validate_issue("\n".join(text))


def test_repeated_out_of_order_fields_are_not_valid():
    text = draft().replace("**Why it matters:**", "**What to do:**", 1)
    assert any("once, in order" in e for e in validate_issue(text))


@pytest.mark.parametrize("url", ["", "VERIFY-URL", "https://example.org/claim",
                                 "/story", "mailto:news@example.com"])
def test_source_must_be_a_real_link_not_a_draft_placeholder(url):
    assert any("named link" in e for e in validate_issue(draft(source=url)))


def test_link_in_reader_action_does_not_count_as_story_source():
    text = draft().replace("Check the label", "[Check](https://www.w3.org/) the label")
    text = text.replace("[Fixture only](https://publisher.invalid-for-fixture.org/notes)", "My guess")
    assert any("named link" in e for e in validate_issue(text))


def test_try_this_present_only_once_and_nonempty():
    for text in [draft().split("## Try this")[0], draft() + "\n## Try this\n",
                 draft().split("Practise")[0]]:
        assert validate_issue(text)


def test_curation_output_prompts_five_checks_and_routing():
    text = render_report({}, {}, 7)
    for check in ["Practical relevance", "Plain language", "Audience impact",
                  "Source quality", "Proportional takeaway"]:
        assert check in text
    assert "3–5" in text and "further reading" in text and "Hold unsupported" in text


def test_cli_reports_editor_signoff_and_fails_when_fields_missing(tmp_path, capsys):
    path = tmp_path / "issue.md"
    path.write_text(draft(), encoding="utf-8")
    assert main([str(path)]) == 0
    assert "editor" in capsys.readouterr().out
    path.write_text(draft(2), encoding="utf-8")
    assert main([str(path)]) == 1
    assert "3–5" in capsys.readouterr().err
