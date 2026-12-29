# Security

Public skill registries have a malware problem. A 2026 scan of almost 4,000 public skills found 76 confirmed malicious ones and critical issues in about 13%. Most of the damage came from scripts, `curl | bash` installs, instructions fetched from the internet at runtime, and hidden text that talks to the agent behind the user's back.

This repo is built to keep all of that out, and a check looks for it on every change.

## What you are installing

- **Skills are plain Markdown.** Each skill folder holds one `SKILL.md` and nothing else. No scripts, no binaries, no dependencies.
- **Skills contain no links.** Nothing is fetched at runtime, so what you read is exactly what runs.
- **Two optional hooks, and they only print files.** `hooks/reminders.json` runs `cat` on [core/always-on.md](core/always-on.md) when a session starts and on [core/each-message.md](core/each-message.md) with each message. They read nothing you type. You can delete them and the skills still work.
- **No network calls, no telemetry, no keys.**

## How it is enforced

[tools/audit_skills.py](tools/audit_skills.py) runs on every pull request. It fails if:
- a skill folder holds anything besides `SKILL.md`, or the repo ships a file type other than Markdown, JSON or PNG
- a skill contains a link
- a skill names one agent or vendor, so they stay usable everywhere
- a hook does anything other than print a file that ships with the plugin
- a skill contains an email address, a path from someone's computer, a key or a private ID
- any file contains hidden or direction-changing Unicode, or a long encoded blob
- any skill pipes a download into a shell, tells the agent to hide things from the user, turns off safety settings, or points at a known exfiltration service

The script uses only the Python standard library and never runs on your machine unless you run it.

## Check it yourself

1. Read the files. The whole plugin is a few pages of Markdown.
2. Run `python3 tools/audit_skills.py` in a clone.
3. Pin a commit, or a release tag if there is one, instead of tracking `main`, and read the diff before you update.

To check anyone else's skill before installing it, use the [skill-audit](skills/skill-audit/SKILL.md) skill in this repo.

## Reporting a problem

Open an issue. For anything sensitive, [message the maintainer on LinkedIn](https://www.linkedin.com/in/briannzau) instead of posting it publicly.
