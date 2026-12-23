"""Print a reader-ready exercise or check the Try this section of an issue."""

import argparse
import re
import sys
from pathlib import Path

CARDS = Path(__file__).resolve().parents[1] / "try-this"
FIELDS = ("Time", "Input", "Starter prompt", "Expected output", "Adapt", "Check", "Privacy", "Access")
HEADING = re.compile(r"^ {0,3}(#{1,2})[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$")
FIELD = re.compile(r"^\*\*(" + "|".join(FIELDS) + r"):\*\*[ \t]*(.*)$")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def visible_lines(markdown):
    """Don't count section examples inside fenced code blocks."""
    fence = None
    for line in markdown.splitlines():
        match = FENCE.match(line)
        if fence:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
        elif match:
            fence = match[1]
        else:
            yield line


def check_issue(markdown):
    """Check the documented card shape, not the privacy or editorial judgment."""
    sections = []
    section = None
    for line in visible_lines(markdown):
        heading = HEADING.match(line)
        if heading:
            section = None
            if heading[1] == "##" and heading[2].strip().casefold() == "try this":
                section = []
                sections.append(section)
        elif section is not None:
            section.append(line)
    if len(sections) != 1:
        return [f"Expected one '## Try this' heading, found {len(sections)}."]

    errors = []
    fields = {}
    current = None
    for line in sections[0]:
        match = FIELD.match(line)
        if match:
            current = match[1]
            if current in fields:
                errors.append(f"Repeated field: {current}.")
            fields[current] = [match[2]]
        elif current:
            fields[current].append(line)

    for name in FIELDS:
        if not any(s.strip() and s.strip() != "---" for s in fields.get(name, [])):
            errors.append(f"Missing or empty field: {name}.")
    quoted = " ".join(line.lstrip()[1:].strip() for line in fields.get("Starter prompt", [])
                      if line.lstrip().startswith(">"))
    if not re.search(r"\[[^\[\]\n]+\]", quoted):
        errors.append("Starter prompt must be a blockquote with a [placeholder].")
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    cmds = parser.add_subparsers(dest="command", required=True)
    cards = {p.stem: p for p in CARDS.glob("*.md") if p.name != "README.md"}
    cmds.add_parser("card", help="print a card to stdout").add_argument("name", choices=sorted(cards))
    cmds.add_parser("check", help="check one issue's Try this section").add_argument("path", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "card":
            sys.stdout.write(cards[args.name].read_text(encoding="utf-8"))
            return 0
        errors = check_issue(args.path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError) as exc:
        parser.exit(2, f"Unable to read Markdown: {exc}\n")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Try this structure OK. Review accuracy and privacy before sharing.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
