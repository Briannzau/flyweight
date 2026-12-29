# Learnings

Lessons that shaped these skills. Format: date | skill | lesson | source. A lesson that shows up twice becomes part of its skill.

- 2026-12-20 | scout | Headline numbers are often higher than independent ones. One popular skill advertised 54% less code; an independent 80-task benchmark measured about 15% less code and 10% lower cost, with the same quality. | blog.jetbrains.com/ai/2026/07/ponytail-skill-claude-tested
- 2026-12-20 | operator | Keep skills generic and read the user's context at runtime, so they can be shared safely. | Design principle
- 2026-12-20 | ship-loop | Run `claude plugin validate .` before publishing a plugin. Names starting with "claude-" are reserved, and the directory asks for a license and an icon of at least 512px. | Validator output
- 2026-12-23 | skill-audit | Most risk in public skills comes from scripts, runtime downloads and hidden text. Plain Markdown with no links removes whole classes of attack, and an automatic check keeps it that way. | Snyk scan of about 4,000 public skills
- 2026-12-23 | all | Some agents list skills by name only, so names have to make sense without a description. | Codex 0.180
- 2026-12-23 | verify | A model can say "I ran it" without running anything. Ask for the raw output. | evals/RESULTS.md
- 2026-12-28 | ship-loop | The last commit title is the first thing a visitor sees. Write it like a release note. | Published releases
- 2026-12-29 | ship-loop, relay | Give every wait a limit and a next step, or an unattended run can spend hours watching a check. | Long unattended runs
- 2026-12-29 | verify, reply | Check "it's live" as the person it is for. An admin seeing a page proves nothing about anyone else. | Release announcements
- 2026-12-29 | skill-audit | A check that errors can look like a clean result. The grep that ships with macOS has no `-P`, so the hidden text check now uses Perl. | Code review
- 2026-12-29 | reconcile | A fixed report template makes an agent print empty sections. Say to leave them out. | evals/RESULTS.md
- 2026-12-29 | all | Run every test without the skill too. The baseline shows what the skill really adds. | evals/RESULTS.md
- 2026-12-29 | all | Chat apps can load a session reminder after the first answer, so the description has to start the skill by itself. Say when to open it, include the words people use, and say why a simple request still needs it. | evals/RESULTS.md
