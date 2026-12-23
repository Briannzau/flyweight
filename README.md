# flyweight

**Small skills that hit above their weight. For any AI agent.**

Nine skills that make your agent cheaper to run and better at the work, in plain Markdown you can read in five minutes. They use the open Agent Skills format, which Claude, ChatGPT, Codex, Gemini CLI, Cursor, Copilot, OpenCode and dozens of other agents read. What we tested in which agent is [listed below](#tested). No scripts, no links, no dependencies, and a check on every change that keeps it that way.

## Efficient: spend less

| Skill | What it does | Inspired by |
|---|---|---|
| [lean](skills/lean/SKILL.md) | Short answers, the build-less ladder ("does this need to exist?"), and cheap tool use: grep before reading, no rereads, no log dumps | Ponytail and other "write less" skills |
| [token-budget](skills/token-budget/SKILL.md) | Keeps long sessions and model-powered features cheap: small always-on context, handoff notes, the smallest model that passes, prompt caching, batching, cost per run | Context engineering practice |
| [codebase-map](skills/codebase-map/SKILL.md) | Builds one small map of a repo and reuses it, so files aren't reread every session | Graphify |

## Powerful: do more

| Skill | What it does | Inspired by |
|---|---|---|
| [operator](skills/operator/SKILL.md) | How to partner on any task: what to read first, when to act and when to ask, how to report, how to learn from it | Daily use |
| [ship-loop](skills/ship-loop/SKILL.md) | Plan, build, test, ship, sized to the task, ending in a live and checked change | Agent Skills |
| [verify](skills/verify/SKILL.md) | Proves work actually works before calling it done: runs the real thing, tries to break it, reports with evidence | "It should work" being wrong too often |
| [scout](skills/scout/SKILL.md) | Turns a shared link or "what's out there?" into a checked list, then builds the idea instead of installing the product | A habit of taking things apart |
| [skill-audit](skills/skill-audit/SKILL.md) | Checks anyone else's skill, plugin, hook or MCP server for malware and prompt injection before you install it | Public skill malware research |
| [dashboard-polish](skills/dashboard-polish/SKILL.md) | A checklist that removes the default AI look, plus motion rules with real durations and easings | A dashboard unslop walkthrough, Transitions.dev |

The ideas are credited above. The text is original and no third-party code is included.

## Safe by design

Public skill registries have a malware problem: a 2026 scan of almost 4,000 skills found 76 malicious ones and critical issues in about 13%. This repo is built to keep those out:

- Every skill is a single Markdown file. Nothing to execute.
- Skills contain no links, so nothing is fetched at runtime.
- The only hook, in the Claude Code plugin, prints a reminder file. Delete it if you like.
- [tools/audit_skills.py](tools/audit_skills.py) runs on every pull request and fails on scripts, links, unsafe hooks, hidden Unicode, encoded blobs and known attack phrases.

Details in [SECURITY.md](SECURITY.md). To check someone else's skill, use [skill-audit](skills/skill-audit/SKILL.md).

## Install

Pick the row that fits your agent. The skill files are identical everywhere.

| Agent | How |
|---|---|
| Codex, Gemini CLI, OpenCode, Cursor, Copilot and most others | Copy the folders inside `skills/` into `~/.agents/skills/` (every project) or `.agents/skills/` (one repo) |
| Claude Code | `/plugin marketplace add Briannzau/flyweight` then `/plugin install flyweight@briannzau`, or copy the folders into `~/.claude/skills/` |
| Claude app | Upload a skill folder in your skills settings |
| ChatGPT | Add the skill from Plugins > Skills, if your plan has it. The Free account we tested doesn't |
| Any other chat | Paste a `SKILL.md` above your request |

```
git clone https://github.com/Briannzau/flyweight
mkdir -p ~/.agents/skills && cp -r flyweight/skills/* ~/.agents/skills/
```

Prefer an installer? `npx skills add Briannzau/flyweight` finds your agents and does the copying. It is a separate project by Vercel and sends usage data unless you set `DISABLE_TELEMETRY=1`.

## Turn them on by default

Skills often sit unused because nothing tells the agent to reach for them. [JetBrains tested one popular skill](https://blog.jetbrains.com/ai/2026/07/ponytail-skill-claude-tested) and it never turned itself on in 10 sessions without a hook. Some agents show the model only skill names, not what they are for. So add a standing instruction once:

- **Coding agents:** paste [core/always-on.md](core/always-on.md) into your `AGENTS.md`, `CLAUDE.md` or `GEMINI.md`. The Claude Code plugin does this for you with a hook that prints that file at session start, and nothing else.
- **Chat apps:** put this line in your custom instructions: "Use lean and operator on every task, verify before saying done, and codebase-map plus ship-loop on coding tasks."

## Before you use them

- **operator** and **ship-loop** lean toward acting. The agent takes reversible steps without asking, but it merges and changes databases on its own only if you have told it that it may.
- Nothing personal is in here. The skills read your context at runtime from whatever you have: project memory, an instructions file, or a context server over MCP.

## Tested

| Agent | What was checked | Result |
|---|---|---|
| Claude app | Full tasks in fresh chats, before the wording was made vendor-neutral | dashboard-polish, scout and skill-audit loaded on their own. verify and lean needed the standing instruction, and lean still sat out a tiny request |
| ChatGPT (Free plan) | verify and skill-audit pasted into a chat | Followed both. Installing wasn't possible on this plan |
| Codex, Gemini CLI, OpenCode | Install and discovery | All nine skills found. No full tasks run yet |
| Claude Code | Plugin install | All nine skills found |

Cursor, Copilot and others read the same folder but were not tested here.

Each skill has fixed checks in [evals/EVALS.md](evals/EVALS.md), and the latest run, including what failed and what hasn't been tested yet, is in [evals/RESULTS.md](evals/RESULTS.md). Rerun them when you change a skill.

## Make them better

- [LEARNINGS.md](LEARNINGS.md): lessons from real tasks. One that shows up twice gets promoted into its skill.
- [IDEAS.md](IDEAS.md): ideas not built yet.
- [docs/ROADMAP.md](docs/ROADMAP.md): what comes next.

Issues and pull requests are welcome. Keep skills generic, short, free of personal data and free of vendor names, bump the `version:` line when you change one, and make sure `python3 tools/audit_skills.py` and `claude plugin validate .` pass.

## License

[MIT](LICENSE). Built by [Brian Nzau](https://www.briannzau.com).
