#!/usr/bin/env python3
"""Offline structural check for a This Week in AI draft; never fetches or sends."""
import argparse
import sys
from pathlib import Path
from urllib.parse import urlsplit

import markdown
from markdown.treeprocessors import Treeprocessor

CANDIDATE_GUIDE = """**Screen each candidate before drafting:**

1. **Practical relevance:** which workflow, cost, tool, privacy rule or decision changes?
2. **Plain language:** explain the change in one or two sentences; define needed terms.
3. **Audience impact:** name the affected team and what changes for them.
4. **Source quality:** open the original or strongest source and locate the supporting passage.
5. **Proportional takeaway:** separate what the source confirms from what it might mean.

Check only 3–5 keepers for the main issue. Put sound but specialist background
in optional further reading. Hold unsupported claims; cut items without an
audience impact. See PRODUCTION-CHECKLIST.md for the editor's sign-off."""

FIELDS = ("What happened:", "Why it matters:", "What to do:", "Source:")


class CaptureBody(Treeprocessor):
    """Use the same Markdown dialect as the email builder, not raw-line regexes."""

    def run(self, root):
        self.body = list(root)


def _blocks(text):
    md = markdown.Markdown(extensions=["extra"])
    capture = CaptureBody(md)
    md.treeprocessors.register(capture, "editorial_body", -100)
    md.convert(text)
    return getattr(capture, "body", [])


def _text(element):
    return "".join(element.itertext()).strip()


def _source(link):
    """Check link shape only. Editorial staff must verify evidence and dates."""
    try:
        url = urlsplit(link.get("href", ""))
        host = (url.hostname or "").lower().rstrip(".")
        reserved = ("example.com", "example.net", "example.org", "example", "test",
                    "invalid", "localhost")
        return (url.scheme in ("http", "https") and "." in host
                and not url.username and not url.password and _text(link)
                and not any(host == h or host.endswith("." + h) for h in reserved))
    except ValueError:
        return False


def validate_issue(text: str) -> list[str]:
    """Return actionable draft errors. Editorial judgement is a separate gate."""
    errors = []
    section = None
    stories_sections = try_sections = 0
    stories = []
    try_has_content = False
    for block in _blocks(text):
        if block.tag in ("h1", "h2"):
            section = _text(block).casefold() if block.tag == "h2" else None
            stories_sections += section == "stories that matter"
            try_sections += section == "try this"
        elif section == "try this" and _text(block):
            try_has_content = True
        elif section == "stories that matter":
            if block.tag == "h3":
                stories.append((_text(block), []))
            elif not stories:
                errors.append("Start each main story with a ### headline.")
            else:
                stories[-1][1].append(block)
    if stories_sections != 1:
        errors.append("Use exactly one '## Stories that matter' section.")
    if not 3 <= len(stories) <= 5:
        errors.append(f"Select 3–5 main stories (found {len(stories)}).")
    if try_sections != 1:
        errors.append("Include exactly one '## Try this' section.")
    elif not try_has_content:
        errors.append("Add a beginner exercise to Try this.")

    for i, (title, blocks) in enumerate(stories, 1):
        prefix = f"Story {i} ({title or 'missing headline'})"
        if not title:
            errors.append(f"{prefix}: give the story a headline.")
        found = []
        for block in blocks:
            label = block[0] if len(block) else None
            if (block.tag != "p" or (block.text or "").strip() or label is None
                    or label.tag != "strong" or _text(label) not in FIELDS):
                errors.append(f"{prefix}: use one labeled paragraph per field.")
                continue
            field = _text(label)
            found.append(field)
            if not _text(block)[len(field):].strip():
                errors.append(f"{prefix}: add text after {field}")
            if field == "Source:" and not any(_source(a) for a in block.iter("a")):
                errors.append(f"{prefix}: add a named link to the original or strongest source.")
        if tuple(found) != FIELDS:
            errors.append(f"{prefix}: expected these fields once, in order: {' '.join(FIELDS)}")
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("issue", type=Path)
    args = parser.parse_args(argv)
    try:
        errors = validate_issue(args.issue.read_text(encoding="utf-8"))
    except (OSError, UnicodeError) as exc:
        parser.exit(2, f"Cannot read {args.issue}: {exc}\n")
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    print("Structure OK. An editor must still confirm sources, plain language and takeaways.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
