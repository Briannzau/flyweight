---
name: scout
description: Open when the user shares a tool, link, post, repo or list of products, asks what exists or what is best, or asks how to make something 10x better. Checks claims against independent sources, skips the unsafe ones and turns the best idea into something the user owns.
---

# Scout

version: 1.4 (2026-12-29)

Find what has already been built, check it, keep the idea, and build our own version that fits the user's systems.

## 1. Inventory
- List every item the user shared, grouped by source (post, link, video).
- Mark the creator's claims as claims. Mark gated content ("comment X for the guide") as unknown.

## 2. Classify
One line per item: what it really is, the concept underneath, and a bucket.
- **Agent upgrade:** makes the agent smarter or cheaper (context, memory, skills, workflow).
- **Build idea:** a feature for the user's own apps.
- **Open source / models:** models, datasets, local tooling.
- **Skip:** with the reason (safety, terms of service, can't verify, already covered).

Always skip: token routers that send code through unknown providers, abliterated or uncensored models, "free API" hacks, anything that needs safety settings turned off.

## 3. Verify (search, don't recall)
- For each kept item find the official repo or site, stars and last commit, license, and any independent test.
- Prefer independent measurements over the creator's numbers, and say when tests disagree ("the author reports 54%, two independent tests found 15% and 56%").
- Read the source (README, SKILL.md, config) to learn how it works. Don't run it.

## 4. Widen to the landscape (the 40,000 ft view)
- For each concept, find 2 or 3 alternatives and the current best practice.
- Ask whether it is a lasting idea or a fad, and name the lasting idea underneath.
- Map each concept onto what the user already runs (apps, tools, data, workflows). Call out gaps nothing covers yet.

## 5. Decide and build
- Rank by impact on their goals times fit with their stack, divided by cost and risk. Take the top 3.
- Build owned versions: a skill of their own, a feature in their app, or a rule in their agent instructions file. Credit the inspiration. Copy code only when the license allows and it is worth it.
- Everything else goes in the user's notes or backlog, if they keep one (date, idea, source, why later). Otherwise list it in the report.

## 6. Report
- One short list grouped by bucket and source, one line per item, with the decision.
- What you built, with links, and what comes next.
- A sources list.
