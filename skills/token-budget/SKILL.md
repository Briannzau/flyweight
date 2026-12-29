---
name: token-budget
description: Keep a long session or an LLM-powered feature cheap without losing quality, by managing the context window, model choice, caching and batching. Use in long sessions, when context is filling up, and when building anything that calls a model (agents, pipelines, chat features, evals).
---

# Token budget

version: 1.2 (2026-12-29)

Quality comes from the right context, not more context. Spend tokens where judgment happens, and let code do the rest.

## In a long session
- Keep always-on context small. An agent instructions file (AGENTS.md, CLAUDE.md, GEMINI.md or similar) should stay under about 100 lines and point to details instead of holding them.
- Load on demand. Skills, docs and maps are read when the task needs them, not up front.
- Before the window fills, or when switching to a new subtask, write a handoff note (goal, done, next, gotchas, key paths, at most 10 lines) where the next session will find it, then continue from the note. For a run with many items, use the relay skill's checklist instead.
- After a long debugging detour, summarize what you learned in 3 lines and drop the dead ends from your reasoning.
- Check context use when a session feels slow or vague (many agents have a `/context` or `/status` command). Large tool results and pasted files are the usual cause.

## Choosing a model (subagents, API code, pipelines)
- Use the smallest model that passes the task's check:
  - Small and fast: extraction, classification, routing, formatting, bulk rewrites.
  - Mid tier: everyday coding and writing.
  - Top tier: planning, hard debugging, reviews, ambiguous calls, anything a person will act on.
- Code does the math and anything deterministic: sums, dates, joins, validation, dedupe. A model never adds up a column.
- Filter with rules before calling a model. Send only the rows or emails that pass a cheap filter.
- Escalate on failure: try the small model, check the output, and retry on a bigger one only when the check fails.

## Caching and batching (when calling the API)
- Order prompts stable to variable: system prompt, tools and reference docs first, the changing request last. Where the provider supports prompt caching, a reused prefix costs a fraction of the price.
- Don't put timestamps or IDs in the stable part. One changed character breaks the cache.
- Send non-urgent bulk jobs through the provider's batch API if it has one. It is usually much cheaper.
- Cap output with the output token limit and ask for structured output (JSON with a schema) instead of prose you then parse.

## Measure
- Log tokens in and out and cost per run for any feature that calls a model. Put a monthly budget next to it.
- Keep a small fixed eval set (10 to 30 cases) and rerun it when you change the model, prompt or context. A cheaper setup that fails the evals is not cheaper.
- State the monthly cost of anything you add, and prefer free tiers first.
