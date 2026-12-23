# Roadmap

## The idea

A personal AI setup has four parts, and each does one job:

| Part | Job |
|---|---|
| Context | What the AI knows about you and your work, kept in one place you control |
| Skills (this repo) | How the AI works: load context, ship, scout, polish, learn |
| Design kit | One look across everything you build |
| The model | The operator that uses the other three |

Skills stay generic and ask the context layer for the personal part. That is what makes them easy to share.

## Done
- Five skills: operator, scout, codebase-map, ship-loop, dashboard-polish.
- Claude Code plugin with a session-start hook.
- MIT license and public release.

## Done (2026-12-23)
- Two groups: Efficient (lean, token-budget, codebase-map) and Powerful (operator, ship-loop, verify, scout, skill-audit, dashboard-polish).
- Safety: plain-Markdown rule, CI audit, SECURITY.md, skill-audit for other people's skills.
- Evals per skill, with results.
- Works with any agent that reads the Agent Skills format. No skill names a vendor, and the audit keeps it that way.

## Next
- Full task runs in Codex, Gemini CLI and OpenCode, and in a ChatGPT plan that has skills.
- Run every eval in fresh chats after each release and publish the table.
- Before and after examples from real tasks.
- A code map served over MCP (where is this, who calls it, what breaks) for repos too big for one Markdown file.

## How updates flow
1. Change the skill here through a pull request and bump its `version:` line.
2. Update your copy: rerun the install, run `/plugin update` in Claude Code, or upload the new version in a chat app.
3. If the change came from a lesson, log it in LEARNINGS.md.
