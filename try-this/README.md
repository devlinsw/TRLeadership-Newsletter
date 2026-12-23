# One “Try this” per issue

Choose **one** 10–15 minute exercise that fits the week's stories or a reader's everyday problem. These reader-ready cards work in a basic text chat; the reader doesn't need to install anything.

| Card | Use it when readers want to… |
| --- | --- |
| [Meeting agenda](meeting-agenda.md) | Prepare a short discussion and leave the decision to people. |
| [Public notice](public-notice.md) | Simplify instructions without inventing promises. |
| [Event checklist](event-checklist.md) | Turn a short list of tasks into checks a helper can use. |

**Editor workflow:** copy the whole card (including its heading) into the issue, **replacing** the template's Try this section. The prompt's bracketed examples are meant to stay in the issue so a reader can copy or replace them. In the repository, `python3 scripts/try_this.py card meeting-agenda` prints the same Markdown without changing any files. Before building the email, run `python3 scripts/try_this.py check issues/issue-002.md` with the actual issue path.

**Write a new card:** follow a card above. State the work problem; give a time budget, fictional input, a paste-ready prompt with example placeholders, expected output, one adaptation, a concrete accuracy check and the human responsible for approval. Include a privacy reminder and an approved free or no-AI option. Identify any paid feature or organizational permission an optional variation would require. Do not ask readers to paste confidential, personal, donor, client, employee or regulated information into a public AI service.

**Before publication:** try the exercise yourself on the fictional input. Is the output useful and checkable without special knowledge or paid access? Who should approve it? Replace an exercise that fails those checks. The command checks structure, not factual accuracy, reader safety or editorial quality.
