"""Contract for the reusable template and historical example, through the real CLI."""
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


class Outline(HTMLParser):
    def __init__(self):
        super().__init__()
        self.headings = []
        self.story_links = []
        self.section = None
        self.tag = None
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in {"h1", "h2", "h3"}:
            self.tag = tag
            self.parts = []
        if tag == "a" and self.section == "Stories that matter":
            self.story_links.append(dict(attrs)["href"])

    def handle_data(self, data):
        if self.tag:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if self.tag and tag == self.tag:
            title = "".join(self.parts).strip()
            self.headings.append((tag, title))
            if tag == "h2":
                self.section = title
            self.tag = None


@pytest.mark.parametrize("name", ["templates/issue-template.md", "sample-issue-001.md"])
def test_weekly_brief_builds_with_intended_outline(name, tmp_path):
    dest = tmp_path / "preview.html"
    run = subprocess.run([sys.executable, str(ROOT / "scripts/build.py"), str(ROOT / name),
                          "-o", str(dest)], check=True, capture_output=True, text=True)
    html = dest.read_text(encoding="utf-8")
    outline = Outline()
    outline.feed(html)
    assert [h for tag, h in outline.headings if tag == "h1"] == ["This Week in AI"]
    assert [h for tag, h in outline.headings if tag == "h2"] == [
        "The week in one minute", "Stories that matter", "Try this", "Watch out for"
    ]
    assert "business leaders" in html and "non-profit staff" in html
    assert run.stdout.count("Subject: ") == run.stdout.count("Preview: ") == 1
    if name.startswith("sample"):
        assert "Illustrative issue, not for distribution" in html
        assert len(outline.story_links) == 3
        assert all(url.startswith("https://") for url in outline.story_links)
        assert "VERIFY" not in run.stdout
    else:
        assert "VERIFY" in run.stdout
        assert "Unsubscribe" in html


def test_sample_connects_each_story_to_a_source_implication_and_action():
    sample = (ROOT / "sample-issue-001.md").read_text(encoding="utf-8")
    stories = sample.split("## Stories that matter", 1)[1].split("## Try this", 1)[0]
    cards = re.split(r"^### ", stories, flags=re.MULTILINE)[1:]
    assert 3 <= len(cards) <= 5
    for card in cards:
        assert re.findall(r"^\*\*([^*]+):\*\*", card, re.MULTILINE) == [
            "What happened", "Why it matters", "What to do", "Source"
        ]
        assert re.search(r"^\*\*Source:\*\* \[[^\]]+\]\(https://[^)]+\)", card, re.MULTILINE)
