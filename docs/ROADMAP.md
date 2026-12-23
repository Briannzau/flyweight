# Roadmap

## Next
- Full task runs in Codex, Copilot, Gemini CLI and OpenCode, and in a ChatGPT plan that has skills.
- Run every eval in fresh chats after each release and publish the table.
- Before and after examples from real tasks, with tokens measured.

## Ideas
- A code map served over MCP (where is this, who calls it, what breaks) for repos too big for one Markdown file. Inspired by Graphify.
- A cheap runner for the evals, so a skill change is tested automatically.
- Rules that load only when matching files are touched, to keep always-on context small.

Have one? Open an issue.

## How updates flow
1. Change the skill through a pull request, bump its `version:` line, and bump the version in all three manifests (`plugin.json`, `.claude-plugin/plugin.json`, `gemini-extension.json`).
2. If the change came from a lesson, log it in [LEARNINGS.md](../LEARNINGS.md).
3. Users update with their agent's plugin update command, or by copying the folders again.
