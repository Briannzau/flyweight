# Learnings

Reusable lessons from real tasks. Format: date | skill | lesson | evidence. A lesson that shows up twice gets promoted into its skill.

- 2026-12-20 | all | A SKILL.md alone rarely self-activates; a session-start hook or a preferences line is what makes skills get used. | JetBrains Ponytail test (0 self-activations in 10 sessions without the hook)
- 2026-12-20 | scout | Creator numbers overstate. Ponytail advertised -54% code; an independent 80-task benchmark measured about -15% code and -10% cost, quality unchanged. | blog.jetbrains.com/ai/2026/07/ponytail-skill-claude-tested
- 2026-12-20 | operator | Skills should stay generic and pull the person's context in at runtime, so they can be shared safely. | Design decision for this repo
- 2026-12-20 | ship-loop | Run `claude plugin validate .` before shipping a plugin. Plugin names starting with "claude-" are reserved; the directory also wants a LICENSE and a 512px+ icon. | Validator output on this repo
- 2026-12-23 | skill-audit | Most public skill risk is scripts, runtime fetches and hidden text, not the Markdown itself. A plain-Markdown, no-links rule removes whole classes of attack, and a CI check keeps it true. | Snyk scan of ~4,000 public skills
- 2026-12-23 | all | Codex 0.180 lists skills by name only, without descriptions, so the description cannot trigger them. The always-on lines in AGENTS.md carry that job. | `codex debug prompt-input`
- 2026-12-23 | verify | A model can say "I ran it" with no run to show for it. The skill now asks for raw output, but one ChatGPT retest still said it ran the code without showing any. | evals/RESULTS.md
- 2026-12-23 | scout | Fresh-chat tests are the honest check: give the prompt without naming the skill and see whether it loads on its own. | evals/RESULTS.md
- 2026-12-23 | lean, verify | Skills about how to work did not load on their own in fresh chats, and rewording the description did not fix it. A line in the claude.ai instructions did for verify; small requests still skip lean. Skills tied to a specific request did load. | evals/RESULTS.md
- 2026-12-28 | ship-loop | "Commit with a plain message" produced titles that read as a play-by-play on a public repo's front page. The skill now asks for release-note wording. | User feedback on a public release
- 2026-12-29 | ship-loop, relay | "Wait for green CI" with no limit let an unattended run spend hours waiting. Every wait now has a limit and a next step. | Real overnight run
- 2026-12-29 | verify, reply | Telling someone "it's live" is where unchecked claims do the most harm. Check as the person it is for, not as an admin. | Repeated in real use, promoted into verify
- 2026-12-29 | skill-audit | A check that errors looks the same as a clean result if nobody reads the error. macOS grep has no `-P`, so the hidden text check never ran there. | Found in review
- 2026-12-29 | reconcile | A fixed report template makes an agent print empty sections. Say to leave them out. | evals/RESULTS.md
- 2026-12-29 | all | Run every eval without the skill too. A strong baseline shows what the skill really adds. | evals/RESULTS.md
