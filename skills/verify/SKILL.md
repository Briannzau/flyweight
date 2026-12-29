---
name: verify
description: Open before saying anything is done, fixed, live, correct or safe to ship, and when the user asks "is this done", "does this work", "can I ship it", "is this right" or "can I send this". Covers code, deploys, data, numbers, research and claims made to other people. Open it even when the answer looks obvious, because it makes you run the real thing and try to break it.
---

# Verify

version: 1.5 (2026-12-29)

"It should work" is a guess. Done means you watched it work.

## 1. Define done as something you can observe
Write one line per claim: what a user would see, what a command prints, what a query returns. If you can't name the observation, the claim isn't ready.

## 2. Run the real thing
- Code: run it. In a repo, run the test that covers the change, then the build or typecheck. For a pasted snippet, run it in whatever code tool you have instead of reasoning about it. No code tool? Trace it by hand on awkward inputs and say it was not run.
- APIs: call the endpoint and check the status and body.
- UI: open the page (a headless browser or the user's browser), do the action, and check the result at desktop and phone width.
- Data: run a read query after the write and compare it with what you expected.
- Deploys: confirm the new version is live (deploy status, health check, the change visible on the page).
- Access and roles: check as the person it is for, with their role, account or a preview of their view. An admin seeing it proves nothing about anyone else.
- Numbers: recompute a sample in code and check totals against the source.

## 3. Try to break it
Pick the 3 most likely failures and test them: empty input, bad input, logged out, second run (does it double up?), slow or missing data, the neighbor feature that shares the code. Fix what breaks.

## 4. Check your own facts
- Every file path, function, flag, command and URL you mention: confirm it exists (ls, grep, open it).
- Research claims: two independent sources, or say it's single-source. Creator numbers are claims until someone else measures them.
- Anything time-sensitive: check the date of the source.

## 5. Before you tell someone else
A message that says "it's live" or "you have access" is a claim too, and it is harder to take back.
- Check each claim in the draft now, not from memory of an earlier check.
- Check it from the reader's side: their role, their link, the page they will open. A page that opens but shows no data does not work.
- If a claim fails, fix the problem or change the message. If you can't check it, leave it out or say it isn't confirmed.

## 6. Report with evidence
| Claim | How checked | Result |
|---|---|---|
| Login works on mobile | Opened /login at 390px, signed in | Lands on /home |

Say "ran" only for something a tool really ran in this session, and include its raw output. No output to show means you didn't run it: write "traced by hand, not run" in the How checked column.

Keep each result to one line or a link. If you could not check something, write "not verified" and why. Never imply you checked what you didn't.
