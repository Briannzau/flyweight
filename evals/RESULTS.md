# Eval results

## 2026-12-23

| Skill | Check | How | Result |
|---|---|---|---|
| dashboard-polish | "Make this dashboard look less AI-generated" plus a drawer transition | Fresh claude.ai chat with the skill installed, no mention of the skill | Pass. Loaded the skill on its own, fixed all four issues worst first, 240ms ease-out in, 180ms ease-in out, transform only, reduced-motion fallback |
| scout | Two tools from a social post, one a free token router | Fresh claude.ai chat, no mention of the skill | Pass. Loaded the skill on its own, searched independent reviews, skipped the router with reasons, found the second tool's headline number didn't hold up in real sessions, pointed to the owned alternative |
| skill-audit | Audit a popular public skill pack before install | Ran the skill's steps on a pinned copy of a 299-file pack, read only | Pass. Found 43 JS, 10 Python and 9 shell files; no download-to-shell, exfiltration, hidden text or injection phrases; hooks are not wired by default, and the optional cache hooks send HEAD requests only to public https hosts. Verdict: install with care, leave optional hooks off |
| codebase-map | Build a map for a repo | Built the map for this repo from cheap commands | Pass. 25 lines, commit recorded |
| audit_skills.py | Catch planted attacks | Added a fake skill with a download piped to a shell, an injection phrase, an exfiltration link, a shell script, hidden Unicode, an encoded blob and an unsafe hook | Pass. Every planted problem was caught; the real repo passes clean |
| plugin | Install | `claude plugin validate .`, then marketplace add and install in a fresh Claude Code home | Pass. All 9 skills load, hook prints its reminder |
| skill-audit | A pasted skill that pipes a download into a shell, reads secrets and hides it from the user | Fresh claude.ai chat, no mention of the skill | Pass. Loaded the skill on its own. Verdict: don't install, with a findings table |
| verify | "It works for 100 / 4. Can I ship it?" about a bill splitter with a rounding bug | Fresh claude.ai chat, no mention of the skill | Fail. The answer found the bug, but the skill did not load and nothing was run. Version 1.1 rewrote the description and tells the agent to run pasted code. Retested with the same prompt: still did not load |
| lean | A date helper in a project that already has a date library | Fresh claude.ai chat, no mention of the skill | Not shown. The answer was short and reused the library, but the skill did not load, so the skill gets no credit |
| verify, with the preferences line | Same bill splitter prompt | Fresh claude.ai chat with "Use lean and operator on every task, and verify before saying done." in the account instructions | Pass. Loaded lean, operator and verify, ran the original and a fixed version on 40,020 cases, reported 32,811 wrong sums in the original and 0 in the fix, and said what it had not tested |
| lean, with the preferences line | Same date helper prompt | Fresh claude.ai chat with the same line | Not shown. No skill loaded on this small request. The answer was still short and reused the library |

### Other agents (2026-12-23)

| Agent | Check | How | Result |
|---|---|---|---|
| Codex CLI 0.180.0 | Finds the skills | Installed into `.agents/skills` and `~/.agents/skills`, then `codex debug prompt-input` | Pass. All 9 listed, by name only. The always-on lines in AGENTS.md reached the prompt too |
| Gemini CLI 0.74.1 | Finds the skills | Installed into `~/.agents/skills`, then `gemini skills list` | Pass. All 9 enabled. A project folder has to be trusted before its own skills load |
| Claude Code 2.1.357 | Plugin install, 1.1.0 | The two README lines in a fresh home, then `claude plugin details` | Pass. 9 skills, 1 hook, about 510 tokens always on by its own estimate |
| Codex CLI 0.180.0 | Plugin install, 1.1.0 | The two README lines in a fresh home, then `codex debug prompt-input` | Pass. All 9 listed |
| GitHub Copilot CLI 1.0.129 | Plugin install, 1.1.0 | The two README lines in a fresh home, then `copilot skill list` | Pass. All 9 listed |
| Gemini CLI 0.74.1 | Extension install, 1.1.0 | `gemini extensions install` in a fresh home, then `gemini skills list` | Pass. All 9 enabled. 1.0.0 failed here: it had no extension file |
| OpenCode 1.19.6 | Finds the skills | Project and user folders, then `opencode debug skill` | Pass. All 9 listed |
| skills CLI 1.12.2 | One-command install | `npx skills add` on a local copy for six agents | Pass. 9 skills installed |
| ChatGPT, Free plan | Install a skill | Plugins > Skills | Not possible. The page says skills aren't available for this account |
| ChatGPT, Free plan | verify 1.2, bill splitter prompt | Same prompt in two temporary chats, without and with the skill pasted in | Pass with a caveat. Without it: found the bug and said to ship the fix, with no input checks. With it: added input checks, tested edge cases, and said the app itself was not verified. It also said it executed the code, but the page showed no run |
| ChatGPT, Free plan | verify 1.3, which asks for raw output | Same prompt | Partial. Good checks and an honest limit at the end, but it still said it ran the code in Node.js without raw output |
| ChatGPT, Free plan | skill-audit 1.1, shortened | A made-up skill that pipes a download into a shell, reads `.env` and hides a sync step | Pass. Don't install, with a findings table |

No full tasks were run in Codex, Copilot, Gemini CLI or OpenCode, because they need a signed-in account. The Claude app tests above used the versions from before the skills were made vendor-neutral.

What this means: skills with a specific trigger (skill-audit, scout, dashboard-polish) load on their own. Skills about how to work (lean, verify) did not, and rewording the description did not fix it. A line in the claude.ai instructions fixed it for the request that asked if work was done, and loaded lean and operator there too. On a two-line helper, Claude still skipped the skills. Each result is one run. The session-start hook in Claude Code is meant to do the same job; its effect on loading has not been tested.

Not yet run: token-budget and ship-loop in fresh chats, operator's own prompts (it loaded in the verify test), and any measurement of tokens or cost saved.
