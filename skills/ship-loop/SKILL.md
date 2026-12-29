---
name: ship-loop
description: Open before writing or changing code in a project, fixing a bug, or opening, merging or deploying a pull request or database change. Open it for small fixes too. It scales down, and it covers the test, the review and the live check that quick fixes skip.
---

# Ship loop

version: 1.6 (2026-12-29). Inspired by Agent Skills (stages) and Ponytail (build less).

Four stages. Size each to the task: a one-line fix runs all four in a minute, a feature gets a written plan. Shrink a stage, never skip it.

## 0. Orient
- Read the codebase map (codebase-map skill) and the agent instructions file (AGENTS.md, CLAUDE.md, GEMINI.md or similar). Note what must never go in this repo, such as secrets, client names or private details, in code, comments, commits or PRs.
- Restate the goal in one sentence. If it reads two ways, take the likelier one and say which.

## 1. Plan
- List the files to touch and the change in each. Name the check that proves it works (test, typecheck, curl, SQL read).
- Run the build-less ladder from the lean skill before writing anything new.
- No new dependency without a one-line reason in the PR body.
- Database change: a migration file, additive and reversible where possible, with the rollback written down.
- More than ~3 files or any schema change: post the plan as a visible checklist. Otherwise keep it short and internal.

## 2. Build
- Small steps; each leaves the code compiling.
- Match the surrounding code: names, patterns, error style. No drive-by refactors.
- Comments explain why, not what, in the same professional voice as the code.

## 3. Test
- Write or update the test that proves the change (for a bug: the test that would have caught it). Red then green when practical.
- Run the narrowest useful set: changed tests, typecheck, lint on touched files. Full suite only when the repo or user asks, or a lot broke.
- On failure rerun only what failed. Don't rerun a passing check when nothing changed.
- Never skip, delete or loosen a test to get green.
- Two tries at the same failure, then change approach. After 15 minutes without progress, write down what you tried and move to the next piece of work.
- UI change: load the page once (headless browser is fine), check the changed state at desktop and ~390px width.

## 4. Ship
Before calling it done, run the verify skill on the change.

Finish the job. If the user's standing rules (memory, preferences or the agent instructions file) let you merge your own PRs and apply database changes, do both without asking for each step. If no rule says so, stop at a green PR and ask once.
1. Branch, commit, push, open the PR: what changed, why, how verified, rollback. Titles name the improvement and the part it touches, the way good release notes do. The last one is the first thing a visitor sees, so never narrate the edit or paste the request in as the title.
2. Review the diff once yourself: debug leftovers, secrets, unrelated edits, repo rules.
3. CI green, mark ready, squash-merge. CI red: fix it within the two-try limit, never merge red. Run the checks locally first, so CI confirms instead of discovers.
   - Don't sit watching CI. Carry on with other work and check back. If it is still running after 15 minutes, turn on auto-merge if the repo and the user's rules allow it, or leave the PR open and say so.
4. Database: apply the migration to production after merge, then run one read query that proves it landed. If one may have half run, check its state before running it again.
5. Deploy: confirm production is live (deploy READY, health check, or the page loads with the change). If blocked, say exactly why and what unblocks it.
6. Iterate in production: if something is off, ship a follow-up PR instead of holding the first.

Still ask first: deleting data or repos, rotating credentials, spending money, anything sent outside the project.

## Report
Lead with the outcome and the link. At most 3 bullets on what changed. End with "Still open:" and a list, or "Still open: nothing".

## Works with
lean for answers, code size and tool use. relay when the work is long, unattended or handed to another session.
