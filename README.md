# This Week in AI

TRLeadership’s Friday briefing helps business leaders and nonprofit staff who are new to artificial intelligence decide what to change at work and what can wait.

## Make an issue

1. Collect links manually or run `python3 scripts/curate.py` for a candidate report from [configured feeds](scripts/feeds.json). Apply the [production checklist](PRODUCTION-CHECKLIST.md) to each change. Keep three to five distinct decisions across both sectors.
2. Start from the [template](templates/issue-template.md) using the commands below. See the [illustrative edition](sample-issue-001.md) for finished copy.
3. Draft **Stories that matter** with **What happened**, **Why it matters**, **What to do** and **Source**. Lead the email with **The week in one minute** drawn from those stories. Follow the stories with one complete [Try This](TRY-THIS.md) exercise, then **Watch out for** and **Glossary** only when needed. Finish the footer and write the subject last.
4. Run the checklist’s fact and preview gates. The [builder](scripts/build.py) prints inbox copy and writes HTML beside the Markdown. It can warn about placeholders but cannot verify claims or destinations.

From the repository root, install dependencies once and start a fresh draft with an unused number.

```bash
python3 -m pip install -r requirements-dev.txt
mkdir -p issues
cp templates/issue-template.md issues/issue-002.md
```

After editing, run these checks and open the resulting HTML locally in a browser. Substitute `sample-issue-001.md` for a ready-made preview.

```bash
python3 scripts/build.py issues/issue-002.md
python3 -m pytest tests/ -v
```

The [tests](tests/) cover the scripts. Inspect each issue separately. See the [changelog](CHANGELOG.md) for past changes and the [original proposal](PROPOSAL.md) for historical context.
