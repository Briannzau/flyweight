# flyweight

**Skills that keep your AI agent light on their feet.**

Twelve skills that help your agent waste less, check its own work and finish the job. Each one is a plain Markdown file you can read in a few minutes. No scripts, no accounts, no dependencies, and nothing to configure.

They work with Claude Code, Codex, GitHub Copilot, Gemini CLI, Cursor, OpenCode and any other agent that reads the open Agent Skills format. In any other AI chat, paste one in.

## Install

Find your agent and run its lines in a terminal.

**Claude Code**
```
claude plugin marketplace add Briannzau/flyweight
claude plugin install flyweight@briannzau
```

**Codex**
```
codex plugin marketplace add Briannzau/flyweight
codex plugin add flyweight@briannzau
```

**GitHub Copilot CLI**
```
copilot plugin marketplace add Briannzau/flyweight
copilot plugin install flyweight@briannzau
```

**Gemini CLI**
```
gemini extensions install https://github.com/Briannzau/flyweight
```

**Cursor, OpenCode and most others**: copy the skills into the shared folder these agents read.
```
git clone https://github.com/Briannzau/flyweight
mkdir -p ~/.agents/skills && cp -r flyweight/skills/* ~/.agents/skills/
```

**Claude app**: open Plugins, choose Add, then Add marketplace, and enter `Briannzau/flyweight`. On a Team or Enterprise plan an owner may need to do this. To add one skill instead, choose Upload plugin and pick its zip from the [latest release](https://github.com/Briannzau/flyweight/releases/latest).

**Other chat apps**: in ChatGPT, use Plugins > Skills if your plan has it. Anywhere else, open a `SKILL.md`, copy it, and paste it above your request.

## Try it

Start a new session and ask for something normal:

- "Is this change ready to ship?" uses **verify**
- "Is this plugin safe to install?" uses **skill-audit**
- "Make this dashboard look less AI-generated" uses **dashboard-polish**
- "What's still open on my list?" uses **reconcile**
- "Reply to this thread for me" uses **reply**
- "Write a prompt for an agent to run overnight" uses **relay**

If a skill doesn't kick in, name it: "use the verify skill". To make them automatic, see [Turn them on by default](#turn-them-on-by-default).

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
| [relay](skills/relay/SKILL.md) | Briefs a long or unattended run, keeps a checklist, puts limits on waiting, and resumes after a stop without redoing or skipping work | Runs that stalled overnight |
| [reconcile](skills/reconcile/SKILL.md) | Checks what really happened before reporting status: a draft isn't sent, a merge isn't live, a promise isn't a result | To-do lists that were out of date |
| [reply](skills/reply/SKILL.md) | Reads the whole thread, answers the real question, skips what the reader knows, and invents nothing | Drafts that needed five rounds of edits |
| [scout](skills/scout/SKILL.md) | Turns a shared link or "what's out there?" into a checked list, then builds the idea instead of installing the product | A habit of taking things apart |
| [skill-audit](skills/skill-audit/SKILL.md) | Checks anyone else's skill, plugin, hook or MCP server for malware and prompt injection before you install it | Public skill malware research |
| [dashboard-polish](skills/dashboard-polish/SKILL.md) | A checklist that removes the default AI look, plus motion rules with real durations and easings | A dashboard unslop walkthrough, Transitions.dev |

The ideas are credited above. The text is original and no third-party code is included.

## Safe by design

Public skill registries have a malware problem: a 2026 scan of almost 4,000 skills found 76 malicious ones and critical issues in about 13%. This repo is built to keep those out:

- Every skill is a single Markdown file. Nothing to execute.
- Skills contain no links, so nothing is fetched at runtime.
- The only hook prints [a short reminder file](core/always-on.md) when a session starts. Delete it if you like.
- [tools/audit_skills.py](tools/audit_skills.py) runs on every pull request and fails on scripts, links, personal data, unsafe hooks, hidden Unicode, encoded blobs and known attack phrases.

Details in [SECURITY.md](SECURITY.md). To check someone else's skill, use [skill-audit](skills/skill-audit/SKILL.md).

## Turn them on by default

Skills often sit unused because nothing tells the agent to reach for them. [JetBrains tested one popular skill](https://blog.jetbrains.com/ai/2026/07/ponytail-skill-claude-tested) and it never turned itself on in 10 sessions without a hook. Some agents show the model only skill names, not what they are for. So add a standing instruction once:

- **Coding agents:** the Claude Code and Gemini CLI installs load [core/always-on.md](core/always-on.md) for you. Codex may ask you to trust the hook that prints it. Anywhere else, paste that file into your `AGENTS.md` or your agent's own instructions file.
- **Chat apps:** put this line in your custom instructions: "Use lean and operator on every task, verify before saying done, reconcile before any status or to-do list, reply for any message I will send, relay for long runs and handoffs, and codebase-map plus ship-loop on coding tasks."

## Before you use them

- **operator** and **ship-loop** lean toward acting. The agent takes reversible steps without asking, but it merges and changes databases on its own only if you have told it that it may.
- **reply** drafts. It sends only when you say to send that message.
- Nothing personal is in here, and the safety check fails if a skill contains an email address, a private path, a key or a private ID. The skills read your context at runtime from whatever you have: project memory, an instructions file, or a context server over MCP.

## What the folders are for

You only need `skills/`. The rest is packaging, because each agent looks for its own file:

| File | Who reads it |
|---|---|
| `skills/` | Every agent. The twelve skills, the same for all of them |
| `plugin.json` | Agents that support the open [Agent Plugins](https://github.com/agentplugins/agent-plugins-spec) standard |
| `marketplace.json`, `.agents/plugins/` | The plugin list, where Copilot and Codex look for it |
| `.claude-plugin/` | Claude Code, whose marketplace install only looks under this name |
| `gemini-extension.json` | Gemini CLI |
| `core/`, `hooks/` | The session-start reminder and the hook that prints it |

## Tested

| Agent | What was checked | Result |
|---|---|---|
| Claude app | Made-up tasks in new chats, some with and without the skill | Every skill tested did its job. A strong model is already good at clear tasks, so the gain was in details it skipped. verify and lean don't load on their own without the standing instruction above |
| Claude Code, Codex, GitHub Copilot CLI, Gemini CLI | The install lines above | All 12 skills installed and listed. No full tasks run in Codex, Copilot or Gemini CLI yet |
| OpenCode | Copied folders | All 12 skills found. No full tasks run yet |
| ChatGPT (Free plan) | verify and skill-audit pasted into a chat, version 1.1 | Followed both. Installing wasn't possible on this plan |

Cursor and others read the same folder but were not tested here. **Cost savings have not been measured yet**, so this page doesn't claim a number.

Each skill has fixed checks in [evals/EVALS.md](evals/EVALS.md), and the latest run, including what failed and what hasn't been tested yet, is in [evals/RESULTS.md](evals/RESULTS.md). Rerun them when you change a skill.

## Make them better

- [LEARNINGS.md](LEARNINGS.md): lessons from real tasks. One that shows up twice gets promoted into its skill.
- [docs/ROADMAP.md](docs/ROADMAP.md): what comes next, and ideas not built yet.

Issues and pull requests are welcome. Keep skills generic, short, free of personal data and free of vendor names, bump the `version:` line when you change one, and make sure `python3 tools/audit_skills.py` and `claude plugin validate .` pass.

## License

[MIT](LICENSE). Built by [Brian Nzau](https://www.briannzau.com).
