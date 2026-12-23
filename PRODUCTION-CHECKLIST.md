# Weekly Production Checklist

Target: ≤ 90 minutes total, Thursday afternoon, ships Friday 7:00 AM local.

## 1. Curate (Mon–Thu, ~5 min/day)

- [ ] Scan sources; save candidate links to a running note (Notion, Apple Notes, whatever — just one place)
- [ ] Start with roughly 12–15 leads. **Keep 3–5 main stories**, not 3–5 links from the same announcement.
- [ ] Apply these five questions to **each** candidate (including tips that don't come from RSS):
  1. **Practical relevance:** What changes in a familiar task, cost, tool, privacy rule or decision?
  2. **Plain-language explainability:** Can you explain it in one or two sentences without assuming AI knowledge? Define an unavoidable term on first use.
  3. **Audience impact:** Name the person affected and why: for example, an office manager deciding who can access meeting notes.
  4. **Source quality:** Open the original announcement, documentation, research or policy. Check the exact passage, date, status, region, cost and eligibility where relevant. If using a secondary source, record why it's the strongest available. A headline, repost or working link alone is not verification.
  5. **Proportional takeaway:** What does the source actually establish? What is your interpretation? Don't turn a pilot result into a general promise or predict an outcome without evidence.

For shortlisted candidates, keep a private scratch note: **reader/task | confirmed change and scope | source URL + supporting passage/date | implication | main/further/hold/cut**. Use the main section only for stories that pass all five checks. Move credible technical background to optional further reading if it helps explain a main story. Hold unsupported claims until verified; cut items with no useful reader impact.
- Sources: The Verge / TechCrunch AI, ZDNet, Microsoft 365 blog, OpenAI blog, Anthropic blog, TLDR AI, LinkedIn

## 2. Draft (Thu, ~40 min)

- [ ] Copy `templates/issue-template.md` → `issues/issue-NNN.md`
- [ ] Under `## Stories that matter`, give each keeper a `###` headline followed by four separate paragraphs in order:
  - **What happened:** One or two sentences reporting only what the evidence supports.
  - **Why it matters:** A concrete implication for a named group. Distinguish possibility from fact.
  - **What to do:** One achievable step, or “No action needed yet.”
  - **Source:** A named link to the original or strongest source. Link additional claims to their own evidence.
- [ ] Include one beginner **Try this** exercise. Link deeper context under optional **Further reading**, not in the main explanation. Include a short glossary only if a necessary term still needs help; cut unused or avoidable terms.
- [ ] Write subject line **last** — it should be the single best item in the issue
- [ ] Preview text ≠ first line of the email (write it deliberately; it's your second subject line)

## 3. Fact-check gate (Thu, ~15 min) — nothing ships without this

- [ ] **Every stat has a live link** to a primary source (the survey/report itself, not a blog citing it)
- [ ] **Every headline link works** and goes where the headline promises
- [ ] **Product claims verified this week** — AI tools change monthly. Feature availability, pricing, and *especially privacy/data-training policies* go stale fast. If you last verified a claim more than ~30 days ago, re-verify.
- [ ] **No empty links.** `[]()` placeholders are for drafting only
- [ ] Run `python3 scripts/editorial.py issues/issue-NNN.md` on the draft itself. If it reports a structural error, correct the draft before building or sending. It checks section and story counts, labels and source-link shape **offline**; it does not verify any facts or visit links.
- [ ] Complete the human gate above before treating a successful structure check as publishable. Read the sample in `sample-issue-001.md` for tone, not as a source for current news.

## 4. Compliance (one-time setup, then automatic)

TRLeadership is Canadian → **CASL applies** (stricter than US CAN-SPAM):

- [ ] Express consent recorded for every subscriber (date + method) — your email platform should do this; confirm double opt-in is enabled
- [ ] Sender clearly identified (business name + mailing address in footer)
- [ ] Working unsubscribe in every send, honored within 10 days
- [ ] Don't import the existing TRLeadership list wholesale unless consent for *this newsletter* is defensible — safest path: email the existing list once inviting them to opt in

## 5. Send (Fri)

- [ ] Send a test to yourself; check on phone (60%+ of opens are mobile)
- [ ] Check dark mode rendering
- [ ] Schedule for 7:00 AM Friday
- [ ] Post one item as a LinkedIn teaser Friday mid-morning, linking to the web version

## 6. Review (5 min, following Mon)

- [ ] Log open rate, click rate, top-clicked item in a simple spreadsheet
- [ ] The top-clicked section tells you what to lead with next week

---

## Kill criteria (decide up front, revisit at issue 12)

- Open rate < 30% for 4 consecutive issues → rework subject lines and lead section
- List growth < 5%/month after issue 8 → rework the CTA/growth loop before writing more issues
- If you dread Thursday afternoons by issue 6 → cut a section. Four sections shipped weekly beats five shipped sporadically.
