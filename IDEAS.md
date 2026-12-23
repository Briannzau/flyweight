# Ideas backlog

Concepts found while scouting, not built yet. Date | idea | source | why later.

## Agent upgrades
- 2026-12-20 | Code-map MCP: expose codebase maps as MCP tools (where is, callers, affected) instead of a markdown file | Graphify MCP server | markdown map first; build when maps get big
- 2026-12-20 | Tiny eval per skill: 5 prompts with expected behavior, rerun when a skill changes | Ponytail benchmark | needs a cheap runner
- 2026-12-20 | Path-scoped rules (only load when matching files are touched) to keep always-on context small | Martin Fowler, context engineering for coding agents | do it when agent instruction files grow
- 2026-12-20 | Temporal memory graph: facts with valid-from/valid-to and links between people, projects and events | Graphiti, Mem0, Cognee, Letta | start with append-only facts that keep their history, then add links

## Build ideas
- 2026-12-20 | Local search over personal data with free embeddings + reranker | Qwen3 Embed and Reranker (open-source shortlist) | pairs with a personal context server
- 2026-12-20 | Voice notes into a personal context server, with local speech to text | Whisper v3, Parakeet | needs the context server first
- 2026-12-20 | Expressive chart and micro-interaction patterns for the design kit | UI library roundup (BoardUI, Evil Charts, Arc UI, Kobra, beUI) | ideas only; check licenses before anything public

## Skipped on purpose
- Free token routers (free-claude-code, OmniRoute): send code through unknown providers, conflict with plan terms.
- Abliterated or uncensored models (Atomic Chat build, abliterated Qwen with autonomous agents): safety.
