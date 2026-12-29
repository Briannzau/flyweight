---
name: relay
description: Open before writing a prompt, brief or handoff for another agent, session or person, before starting work that is long, overnight or unattended, and when picking up work that stopped, crashed or lost its context. Adds the stop rules, checklist and resume steps that keep a run from stalling or forgetting items.
---

# Relay

version: 1.1 (2026-12-29)

Long runs fail in three ways: the brief left something out, the agent got stuck waiting, or it forgot the plan halfway. Put the plan in a file, put limits on every wait, and anyone can pick up the baton.

## 1. Write the brief
One file, short enough to reread. A cold reader with no chat history must be able to start from it.
- **Goal:** what is true when this is finished, in one or two sentences, and why it matters.
- **Already known:** what was checked, decided or ruled out, with paths and links. This is what stops the next agent from redoing your research.
- **Work, in priority order:** each item says what is wrong now, what good looks like, and the check that proves it. Mark facts you confirmed and guesses you didn't.
- **Limits:** what not to touch, what needs a yes first, any spending cap, and the stop rules below.
- **Finish:** what to update and what to report.

Do every step you can do yourself before handing over. Never put a password, key or token in a brief; name where it lives.

## 2. Keep a checklist beside it
A second small file, one line per item, updated as each item finishes and never saved up for the end:

```
Run: <name>   Brief: <path>   Updated: <time>
Now: <the item in progress and the very next step>
- [x] 1. <item> | proof: <link, commit or output>
- [ ] 2. <item>
- [~] 3. <item> | skipped: <reason, what was tried>
```

`[x]` needs proof. Built but not live is still `[ ]`, with a note saying so. If you can't write files, keep the checklist in your replies.

## 3. Stop rules
Use the brief's own limits. If it has none:
- **Two tries** at the same problem, then change approach or skip it with the reason.
- **15 minutes** without visible progress on an item: log it and move on.
- **Never sit in a wait loop.** Start the slow thing, do the next item, check back once. Every wait has a limit set before it starts.
- **Blocked on a person:** do everything around it, record the exact step needed, and keep going.
- **Never skip past** a failing safety check, a data loss risk or a step that needs a yes. Those stop that item, not the run.

## 4. Resume
After a stop, a compaction or a handoff, before doing anything else:
1. Reread the brief and the checklist. Your summary of them is not the same thing.
2. Compare the checklist with reality: recent commits, open changes, what is live. Work often got further than the file says.
3. Fix the checklist, say in one line where you are picking up, and continue. Don't restart finished items.

Before repeating a step that may have half finished, check whether it already happened. That matters most for sends, payments, migrations and deletes.

## 5. Finish
- Every item is `[x]` with proof or `[~]` with a reason.
- Report the outcome first, then what was skipped and why, then "Still open:" with only what a person must do.
- Run the verify skill on the claims in the report if it is installed.
