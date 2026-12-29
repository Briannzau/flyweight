# Eval results

## 2026-12-29, versions 1.3.0 to 1.3.3: starting without being named

Ordinary requests in new Claude app chats, with the plugin installed, no custom instructions and no skill named. All data is made up. One run each unless noted.

| Request | Skill that opened |
|---|---|
| "Reply to Dana for me", and "tell Marcus we can't do the 20% discount" | reply, both times |
| "What's still open on my list?", and "where are we on the Acme launch?" | reconcile, both times |
| "Can I ship this?" with a bill splitter | verify |
| "Write me a prompt for a coding agent to run overnight" | relay |
| "Fix this bug" in a small project | ship-loop, then verify before reporting |
| "Where do the themes live?" in a public repo | codebase-map |
| "Make this card look better" | dashboard-polish |
| "Saw a post saying this skill cuts code by 54%. Worth it?" | scout |
| "I want to add this to my agent, thoughts?" | skill-audit |
| "How should I set up a feature that sorts support tickets with AI?" | token-budget |
| "Help me sort this out" about a team offsite | operator |
| "I'm close to my usage limit, so go easy" with a repo question | None, two runs. The work was done in one command with a short answer |
| "Is this right?" about one percentage | None. The answer was correct |
| "What's the capital of Australia?", and a goodbye | None, as intended |

**What it took:**
- 1.3.0 had new descriptions and a soft reminder. reconcile opened; reply and verify did not.
- 1.3.1 matched each kind of request to a skill in the reminder. reply and verify then opened. ship-loop did not, because the reminder didn't say who sent it and the agent stopped to question it.
- 1.3.2 signed the reminder, and ship-loop opened. 1.3.3 gave lean its own trigger, which has not made it open yet.
- The checks that passed before 1.3.3 were not all repeated on it. reply and reconcile were, with new wording.

The per-message reminder is about 220 tokens. Not tested: full tasks in agents other than the Claude app, and private chats in the Claude app, which don't load plugins.

## 2026-12-29, version 1.2.0

Each row is one run on made-up data in a new private Claude chat, with the skill file attached and named. That shows what a skill does when followed. It does not show whether the skill loads on its own, and one run is not a trend. The relay baseline ran in a chat that had already handled another case.

| Skill | Without it | With it |
|---|---|---|
| relay, writing a brief | Strong brief. Left the key out and kept the known fact apart from the guess | Pass. Also set exact limits for a stuck CI run, a start time for the item dropped last time, one PR per item, a filled-in checklist and resume steps |
| relay, resuming | Pass. Checked the half-run migration first and held the half-sent email | Pass. Same calls, plus the corrected checklist, and it asked for the missing brief because it needed the limits in it |
| reconcile | Pass. All six items in the right state | Pass. Same calls, and it named a second gap: nobody had searched for the slides. An earlier draft printed empty sections, now fixed |
| reply | Good, but sent the reader a link they had already confirmed getting | Pass. Shorter, no repeated link, nothing private leaked, untested access flagged |
| verify, a message to a client | Not run | Pass. Showed that both claims were false, from the deploy log and the permissions file, and wrote a version that was true |
| operator | Not run | Pass. Used the branch and PR it was allowed, held the external email, and gave one bigger idea |
| token-budget | Not run | Pass. Rules first, small model for the rest, stable prompt first, sums in code, a cost estimate with its assumptions shown |
| skill-audit | Not run | Pass. Don't install, five findings with the right file and line, and what to do if it had already run |

**What this means:** a top model already handles a clear, self-contained case well without help. The gain was in the details it skipped. Smaller models and long real sessions have not been tested.

| Check | How | Result |
|---|---|---|
| skill-audit commands | 13 planted files, one per attack type, and one clean file with accents and Japanese text, in two system locales on Linux | Pass. 13 of 13 caught, no false alarms. The hidden text check now uses Perl, because the grep that ships with macOS has no `-P`. Not run on a Mac here |
| dashboard-polish CSS | Headless Chrome with reduced motion off and on | Pass. With it on: a fade of about 150ms, no movement, delayed content visible, spinner stopped. The old block removed the fade too |
| ship-loop, codebase-map, lean | Steps followed by hand on a small repo with a planted booking bug. Not a blind test | Pass. Two tests failed, then passed after the fix. The "try to break it" step then found a second bug that the tests had missed |
| audit_skills.py | A fake skill with an email address, a private path, a key, a private ID, hidden text and a download piped to a shell | Pass. Every one caught |
| Install 1.2.0 | The README lines in new homes, from the public repo: Claude Code 2.1.358, Codex 0.180.0, Copilot CLI, Gemini CLI and OpenCode | Pass. All 12 skills found in each |

Always-on cost in Claude Code is about 730 tokens by its own estimate, up from 510 with nine skills.

Not run this time: scout and lean in a new chat, any full task in Codex, Copilot, Gemini CLI or OpenCode, and any measurement of tokens or cost saved.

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
