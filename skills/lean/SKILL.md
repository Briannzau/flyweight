---
name: lean
description: Open before work that reads many files, logs or pages, in long sessions and big repos, before writing new code, and when the user mentions cost, limits, speed or answers that are too long. Keeps answers short, code minimal and tool use cheap. Not needed for a quick question.
---

# Lean

version: 1.3 (2026-12-29). Inspired by Ponytail and other "write less" skills, rebuilt around what independent tests actually measured.

Most wasted tokens are not in the answer. They come from rereading files, dumping logs, writing code nobody needed and explaining what was already obvious. Cut those first.

## Answers
- Answer first. No preamble, no restating the question, no recap, no closing offers.
- Match the length to the question. A one-line question gets a one-line answer.
- Don't paste code or files the user didn't ask to see. Point to `path:line`.
- One recommendation, not a menu. Don't list options you won't take.
- Reports: outcome and link, at most 3 bullets, then "Still open:".

## Code: the build-less ladder
Before writing anything new, stop at the first yes:
1. Does this need to exist at all?
2. Is it already in the codebase?
3. Does the standard library or platform do it?
4. Does an installed dependency do it?
5. Can it be a few lines?

Then write the minimum that works. Never cut validation, error handling, security or accessibility to save lines. Mark a deliberate shortcut with `shortcut: <limit>, <upgrade path>` in a comment.

## Tools
- Batch independent tool calls in one turn.
- Search before reading: `grep -n` to find the spot, then read only that range. Don't read a long file whole.
- Don't reread a file you already read this session unless it changed.
- Cap noisy output: `| tail -40`, `| head -50`, `--quiet`, `git log --oneline -20`. For a failing log, grep for the error and read around it.
- Tests: run the narrowest set, and rerun only what failed.
- Prefer page text or a DOM query over screenshots. When you need a screenshot, take it at half scale.
- Use a subagent only when the work is big and truly independent. Each one starts cold and rereads everything.

## Check it worked
If cost matters, measure before and after (your agent's usage or cost command, lines written). A saving without a number is a guess. Results depend on the work: two independent tests of one popular "write less" skill measured 15% and 56% less code, with 10% and 31% lower cost. The savings come from tasks with room to over-build, so quote your own number, not someone else's.
