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

**Claude app**: open Plugins, choose Add, then Add marketplace, and enter `Briannzau/flyweight`. On a Team or Enterprise plan an owner may need to do this. To add one skill instead, download its `SKILL.md` from the [skills folder](skills) and choose Upload plugin.

**Other chat apps**: in ChatGPT, use Plugins > Skills if your plan has it. Anywhere else, open a `SKILL.md`, copy it, and paste it above your request.

## Try it

Start a new session and ask for something normal:

- "Is this change ready to ship?" uses **verify**
- "Is this plugin safe to install?" uses **skill-audit**
- "Make this dashboard look less AI-generated" uses **dashboard-polish**
- "What's still open on my list?" uses **reconcile**
- "Reply to this thread for me" uses **reply**
- "Write a prompt for an agent to run overnight" uses **relay**

You don't have to name a skill or change any settings. To pick one yourself, say "use the verify skill".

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
| [verify](skills/verify/SKILL.md) | Proves work actually works before calling it done: runs the real thing, tries to break it, reports with evidence | Daily use |
| [relay](skills/relay/SKILL.md) | Briefs a long or unattended run, keeps a checklist, puts limits on waiting, and resumes after a stop without redoing or skipping work | Daily use |
| [reconcile](skills/reconcile/SKILL.md) | Checks what really happened before reporting status: a draft isn't sent, a merge isn't live, a promise isn't a result | Daily use |
| [reply](skills/reply/SKILL.md) | Reads the whole thread, answers the real question, skips what the reader knows, and invents nothing | Daily use |
| [scout](skills/scout/SKILL.md) | Turns a shared link or "what's out there?" into a checked list, then builds the idea instead of installing the product | Daily use |
| [skill-audit](skills/skill-audit/SKILL.md) | Checks anyone else's skill, plugin, hook or MCP server for malware and prompt injection before you install it | Public skill malware research |
| [dashboard-polish](skills/dashboard-polish/SKILL.md) | A checklist that removes the default AI look, plus motion rules with real durations and easings | A dashboard unslop walkthrough, Transitions.dev |

The ideas are credited above. The text is original and no third-party code is included.

## Safe by design

Public skill registries have a malware problem: a 2026 scan of almost 4,000 skills found 76 malicious ones and critical issues in about 13%. This repo is built to keep those out:

- Every skill is a single Markdown file. Nothing to execute.
- Skills contain no links, so nothing is fetched at runtime.
- The two hooks only print short text files from this repo: [one](core/always-on.md) when a session starts and [one](core/each-message.md) with each message.
- [tools/audit_skills.py](tools/audit_skills.py) runs on every pull request and fails on scripts, links, personal data, unsafe hooks, hidden Unicode, encoded blobs and known attack phrases.

Details in [SECURITY.md](SECURITY.md). To check someone else's skill, use [skill-audit](skills/skill-audit/SKILL.md).

## How they start on their own

Install the pack and work as usual. There are no settings to change.

- Every skill's description says when to open it, and most agents read those descriptions from the first message.
- In agents that support plugin hooks, [a short reminder](core/always-on.md) loads with each session and [a shorter one](core/each-message.md) comes with each message. Gemini CLI loads the first one as context.
- Quick questions are left alone, so small talk stays cheap.

If you copied the folders instead of installing the plugin, you can paste [core/always-on.md](core/always-on.md) into your `AGENTS.md` for the same effect. Codex may ask you to trust the hooks the first time.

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
| `core/`, `hooks/` | The two short reminders and the hooks that print them |

## Tested

| Agent | What was checked | Result |
|---|---|---|
| Claude app | Ordinary requests in new chats, with no skill named and no settings changed | 11 of 12 skills opened on their own. lean hasn't yet, though the answers stayed short. [Results](evals/RESULTS.md) |
| Claude Code, Codex, GitHub Copilot CLI, Gemini CLI, OpenCode | The install steps above | All 12 skills load in each |
| ChatGPT (Free plan) | verify and skill-audit pasted into a chat | Followed both. That plan has no skill install |

Full tasks have only been run in the Claude app so far. Cursor and others read the same folder but were not tested. Cost savings have not been measured, so this page doesn't claim a number.

Each skill has fixed checks in [evals/EVALS.md](evals/EVALS.md), and the latest run, including what failed and what hasn't been tested yet, is in [evals/RESULTS.md](evals/RESULTS.md). Rerun them when you change a skill.

## Make them better

- [LEARNINGS.md](LEARNINGS.md): lessons from real tasks. One that shows up twice gets promoted into its skill.
- [docs/ROADMAP.md](docs/ROADMAP.md): what comes next, and ideas not built yet.

Issues and pull requests are welcome. Keep skills generic, short, free of personal data and free of vendor names, bump the `version:` line when you change one, and make sure `python3 tools/audit_skills.py` and `claude plugin validate .` pass.

## License

[MIT](LICENSE). Built by [Brian Nzau](https://www.briannzau.com).
