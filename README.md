# This Week in AI | TRLeadership

A Friday briefing for business leaders and non-profit staff who are new to artificial intelligence (AI). Readers should leave knowing what changed, whether it affects their team, and one small thing they can try. No technical background or paid AI account is assumed.

[Read the illustrative issue](sample-issue-001.md) · [Start a draft](templates/issue-template.md) · [Production checklist](PRODUCTION-CHECKLIST.md)

## What goes in an issue

1. **The week in one minute.** Give the week's main takeaway in two or three sentences.
2. **Stories that matter.** Pick three to five developments. For each, say what happened, why it matters to a specific team, what to do (including “No action needed yet”), and link the dated source. Put facts in the first part and your interpretation in the second.
3. **Try this.** One short exercise using fictional or public inputs, a copyable prompt, a free option and a human check.
4. **Watch out for.** Where relevant, name one practical risk and what to do about it. Add a short glossary or links for further reading only if they help.

Include both business and non-profit examples across the issue; not every story needs to apply to everyone. Explain unfamiliar terms on first use, and qualify claims about price, eligibility or rollout. The [original strategy proposal](PROPOSAL.md) is background; this format and the current template supersede its naming and section suggestions.

## Draft, check and build

Set up an isolated Python environment, then run `python -m pip install -r requirements-dev.txt` (or `requirements.txt` for the build tools only).

```sh
python3 scripts/curate.py                        # collect candidates under issues/
cp templates/issue-template.md issues/issue-002.md
# Edit the draft. Use the next unused issue number.
python3 scripts/build.py issues/issue-002.md     # writes HTML and prints subject + preview
python -m pytest tests/ -v
```

In the combined editorial workflow, use a card from `try-this/` (e.g. `python3 scripts/try_this.py card meeting-agenda`) or write one in that format. Run `python3 scripts/try_this.py check issues/issue-002.md` and `python3 scripts/editorial.py issues/issue-002.md` before building the final copy.

**Before publication:** Open each source and verify the event date, claims, costs and access restrictions; look for hype and unexplained jargon. Read the result as someone using AI for the first time. Ask a second reader to point to the practical takeaway. Replace every draft marker, supply the actual sender address, and test the unsubscribe link and footer in the email platform. An HTML build is a preview, not fact-checking, scheduling or sending.

Keep private drafts and subscriber information out of sample issues and test fixtures.
