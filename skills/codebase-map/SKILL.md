---
name: codebase-map
description: Open at the start of any coding task in a repo, and for questions such as "where is this", "how does this work" or "what touches this". Builds one small map of the repo and reuses it, so files are not reread every session. Refresh it after merges.
---

# Codebase map

version: 1.2 (2026-12-29). Inspired by Graphify.

Goal: answer "where is X" and "what touches Y" from one small file instead of grepping and rereading the repo every session.

## Where the map lives
- If your setup has a folder that outlives the session and is shared between sessions: `codemaps/<owner>-<repo>.md` in that folder.
- Otherwise: `.agents/CODEMAP.md` in the repo root. Commit it only if the repo already tracks `.agents/` or the user okays it.
- If the repo already has a map somewhere else, keep using that one.
- One map per repo. Never copy content from one repo's map into another's, and keep work repos and personal repos fully separate.

## Start of every task
1. Read the map if it exists. Compare its `commit:` line with `git rev-parse HEAD`.
2. Same commit: trust it and go straight to the files it names.
3. Different commit: run `git diff --name-only <mapcommit>..HEAD` and refresh only the sections for those paths.
4. No map: build one (below) in a single pass, then start the task.

## Build (cheap commands, not full-file reads)
- Shape: `git ls-files | wc -l` and `git ls-files | sed 's|/[^/]*$||' | sort | uniq -c | sort -rn | head -40`.
- Read README, the agent instructions file (AGENTS.md, CLAUDE.md, GEMINI.md or similar), package.json or pyproject, root configs, and entry points.
- Exports and routes per area: `grep -rnE "^export (default )?(async )?(function|const|class)|router\.|app\.(get|post)|@app\.route|^def " <dir> | head -80`.
- Hub modules: `grep -rhoE "from ['\"](@/|\.\./|\./)[^'\"]+" src | sort | uniq -c | sort -rn | head -40`.
- Churn: `git log --since=90.days --name-only --pretty=format: | sort | uniq -c | sort -rn | head -20`.
- Data: migration and schema file names, table list.

Read whole files only for hubs and entry points.

## Format (under ~250 lines / 12 KB)
```
# CODEMAP <owner>/<repo>
commit: <sha>  built: <date>
## Run
install / dev / test / lint / typecheck commands; env var NAMES only
## Layout
path/ - one line on what lives there
## Hubs (most imported or most changed)
path - role - key exports
## Flows
"user signs in": route -> handler -> service -> table
## Data
table/model -> files that read or write it
## Gotchas
build quirks, flaky tests, deploy rules, things that bit you
## Open questions
```

## Use
- Before searching or opening files, look the path up in the map. Read only the named files, and only the ranges you need (`grep -n`, then `sed -n 'a,bp'`).
- Don't reread a file already read this session unless it changed.
- If the map was wrong, fix that line right away.

## Update
- After your change merges, or when the diff touched a mapped section: edit those lines and bump `commit:`.
- Add any gotcha you hit. Delete lines that are no longer true; the map is a snapshot, not a history.
- Never put secrets, tokens, customer data or personal details in the map.
