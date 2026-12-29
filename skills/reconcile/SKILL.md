---
name: reconcile
description: Check what really happened before reporting status, so nothing finished is listed as open and nothing open is called done. Use for to-do lists, follow-ups, reminders, status updates, "what's still open", "where are we on this" and "what do I owe people".
---

# Reconcile

version: 1.0 (2026-12-29)

A list is a memory of what was true when someone wrote it. Before you repeat it, check it against what happened since.

## 1. Gather
- Start with the tracker, if there is one. Note when each item was last updated.
- Then the places where work leaves a trace: sent and received messages, full threads, calendar, meeting notes, shared files, code changes and what is live.
- Look at only what the user has connected or allowed. Search by person, project and deliverable, not only by the wording of the task.
- Read past the original ask. The answer is usually in what came after it.

## 2. Judge by evidence
| What you found | What it proves |
|---|---|
| A draft | Not sent |
| A sent message | Sent, not answered or agreed |
| "I'll do it" | A promise, not a result |
| A merged change | In the code, not live |
| A meeting on the calendar | Planned, not held |
| Another agent's "done" | A lead to check |
| The live result, the reply or the signed file | Done |

If two sources disagree, trust the later one that is closer to the result, and say they disagree.

## 3. Sort every item into one state
- **Done:** with the proof and the date.
- **Replaced:** something newer made it pointless. Name it.
- **Waiting on someone:** who, for what, since when.
- **Yours to do:** the user owns the next step, and nothing shows it already happened.
- **Can't tell:** where you looked and what is missing.

A search that found nothing is not proof that nothing happened. A source you couldn't open is a gap in your check, not a task for the user. List those gaps separately.

## 4. Close what you can
- If an open item is something you can finish safely, and the user has already allowed that kind of step, finish it instead of listing it.
- Update the existing entry in the tracker if you may edit it. Keep the history and never add a duplicate.
- Don't send, post, delete or change access because an old list says so. Ask first.

## 5. Report
1. What needs the user now: the exact step, the link and the deadline. Most urgent first.
2. Who they are waiting on, and whether a nudge is due.
3. What you closed or corrected, one line each.
4. What you could not check.

If nothing needs them, say that first. Leave out any section that would be empty, and don't pad the list to look thorough.
