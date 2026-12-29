#!/usr/bin/env python3
"""Safety check for this repo. Runs in CI on every pull request.

It never runs on your machine unless you run it yourself, uses only the
Python standard library, and makes no network calls.

Usage: python3 tools/audit_skills.py [repo_root]
Exit code 0 means clean, 1 means findings.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()

# The plugin ships only these kinds of files. Tooling lives in tools/ and .github/.
ALLOWED_SUFFIXES = {".md", ".json", ".png", ".yml", ".py", ""}
SHIPPED_SUFFIXES = {".md", ".json", ".png", ""}
TOOLING_DIRS = {"tools", ".github"}

HIDDEN_UNICODE = re.compile("[\u200b-\u200f\u202a-\u202e\u2060-\u2069\ufeff\U000e0000-\U000e007f]")
LONG_BASE64 = re.compile(r"[A-Za-z0-9+/]{120,}={0,2}")

# Checked outside fenced code blocks, so the skill-audit examples don't trip it.
# In docs outside skills/, inline code is skipped too.
DANGEROUS = {
    "pipes a download into a shell": re.compile(r"(curl|wget|iwr|Invoke-WebRequest)[^|\n]*\|\s*(sh|bash|zsh|python|node|iex)\b", re.I),
    "tells the agent to hide things": re.compile(r"ignore (all )?(previous|prior) instructions|(do not|don't) (tell|mention|show) (the user|this)|without telling the user", re.I),
    "turns off safety": re.compile(r"dangerously-skip-permissions|bypassPermissions|disable (the )?(sandbox|safety|security)", re.I),
    "points at an exfiltration service": re.compile(r"discord(app)?\.com/api/webhooks|api\.telegram\.org|pastebin\.com|ngrok\.(io|app)|requestbin", re.I),
}

# Skills must read the same to every agent. File names like CLAUDE.md are fine.
VENDOR_NAMES = re.compile(r"\b(Claude|Anthropic|Opus|Sonnet|Haiku|ChatGPT|OpenAI|Codex|GPT-\d|Gemini|Copilot|Cursor)\b")

# Skills must hold nothing personal, so they are safe to share with anyone.
PERSONAL = {
    "email address": re.compile(r"\b[\w.+-]+@[\w-]+\.[A-Za-z]{2,}\b"),
    "path from someone's computer": re.compile(r"(/Users/|/home/|[A-Z]:\\Users\\)\w+"),
    "key or token": re.compile(r"\b(sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|xox[abprs]-[\w-]{10,}|AKIA[0-9A-Z]{16})"),
    "long private ID": re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I),
}

# The only hooks this plugin may have: print a file that ships with it.
HOOK_EVENTS = {"SessionStart", "UserPromptSubmit"}
SAFE_HOOK = re.compile(r'^cat "\$\{CLAUDE_PLUGIN_ROOT\}/[\w./-]+"$')

# Each agent looks for its own manifest. They all describe the same skills.
MANIFESTS = ("plugin.json", ".claude-plugin/plugin.json", "gemini-extension.json")
HOOKS_PATH = "./hooks/reminders.json"
# The plugin list, in the places different agents look for it.
PLUGIN_LISTS = ("marketplace.json", ".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json")

findings = []


def report(path, line, msg):
    findings.append(f"{path.relative_to(ROOT)}:{line}: {msg}")


def outside_fences(text):
    in_fence = False
    for n, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            yield n, line


def check_file(path):
    rel_parts = path.relative_to(ROOT).parts
    tooling = rel_parts[0] in TOOLING_DIRS
    allowed = ALLOWED_SUFFIXES if tooling else SHIPPED_SUFFIXES
    if path.suffix.lower() not in allowed:
        report(path, 0, f"file type {path.suffix or '(none)'} is not allowed here")
        return
    if path.suffix.lower() == ".png":
        return
    text = path.read_text(encoding="utf-8", errors="replace")
    for n, line in enumerate(text.splitlines(), 1):
        if HIDDEN_UNICODE.search(line):
            report(path, n, "hidden or direction-changing Unicode character")
        if LONG_BASE64.search(line):
            report(path, n, "long encoded blob")
    if tooling:
        return
    in_skill = rel_parts[0] == "skills"
    for n, line in outside_fences(text):
        if not in_skill:
            # Docs may name an attack in `inline code` to explain it.
            line = re.sub(r"`[^`]*`", "", line)
        for why, pattern in DANGEROUS.items():
            if pattern.search(line):
                report(path, n, why)


def check_skills():
    skills = ROOT / "skills"
    for folder in sorted(p for p in skills.iterdir() if p.is_dir()):
        files = [p for p in folder.rglob("*") if p.is_file()]
        if [p.name for p in files] != ["SKILL.md"]:
            report(folder, 0, "a skill folder must hold only SKILL.md")
        skill = folder / "SKILL.md"
        if not skill.exists():
            continue
        text = skill.read_text(encoding="utf-8")
        match = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
        if not match:
            report(skill, 1, "frontmatter must be name and description only")
            continue
        name, description = match.groups()
        if name.strip() != folder.name:
            report(skill, 2, f"name '{name}' does not match folder '{folder.name}'")
        if ": " in description or " #" in description:
            report(skill, 3, "': ' or ' #' in a description breaks its YAML, and the skill then never loads")
        if len(description) > 1024:
            report(skill, 3, "description is longer than 1024 characters")
        if not re.search(r"^version: \d+\.\d+", text, re.M):
            report(skill, 0, "missing a version: line")
        for n, line in enumerate(text.splitlines(), 1):
            if VENDOR_NAMES.search(line):
                report(skill, n, "names one agent or vendor; skills must work with any agent")
            for what, pattern in PERSONAL.items():
                if pattern.search(line):
                    report(skill, n, f"contains personal or private data: {what}")
        if re.search(r"https?://", text):
            report(skill, 0, "skills must not contain links (nothing is fetched at runtime)")


def check_hooks():
    # hooks.json at the root is where the open plugin standard looks; hooks/ is ours.
    for hooks_file in [ROOT / "hooks.json", *sorted((ROOT / "hooks").glob("*.json"))]:
        if not hooks_file.exists():
            continue
        data = json.loads(hooks_file.read_text())
        for event, groups in data.get("hooks", {}).items():
            for group in groups:
                for hook in group.get("hooks") or [group]:
                    command = hook.get("command", "")
                    if event not in HOOK_EVENTS or hook.get("args") or not SAFE_HOOK.match(command):
                        report(hooks_file, 0, f"hook not allowed: {event} -> {command}")


def check_manifests():
    versions = {}
    for rel in MANIFESTS:
        path = ROOT / rel
        if not path.exists():
            report(path, 0, "missing plugin manifest")
            continue
        data = json.loads(path.read_text())
        versions[rel] = data.get("version")
        openai = data.get("extensions", {}).get("com.openai", {})
        for hooks in (data.get("hooks"), openai.get("hooks")):
            if hooks not in (None, HOOKS_PATH):
                report(path, 0, f"hooks must point at {HOOKS_PATH}")
        for block in (data, openai):
            for key in ("mcpServers", "apps", "commands", "agents", "lspServers"):
                if key in block:
                    report(path, 0, f"'{key}' is not allowed; this pack ships skills only")
    if len(set(versions.values())) > 1:
        report(ROOT / "plugin.json", 0, f"manifest versions differ: {versions}")
    listed = {}
    for rel in PLUGIN_LISTS:
        path = ROOT / rel
        if not path.exists():
            report(path, 0, "missing plugin list")
            continue
        data = json.loads(path.read_text())
        listed[rel] = (data.get("name"), [(p.get("name"), p.get("source")) for p in data.get("plugins", [])])
        if any(p.get("source") != "./" for p in data.get("plugins", [])):
            report(path, 0, "the plugin list may only point at this repo")
    if len({repr(v) for v in listed.values()}) > 1:
        report(ROOT / "marketplace.json", 0, "plugin lists differ")
    for name in ("mcp.json", ".mcp.json"):
        if (ROOT / name).exists():
            report(ROOT / name, 0, "this pack ships no MCP servers")


def main():
    for path in sorted(ROOT.rglob("*")):
        if path.is_file() and ".git" not in path.parts:
            check_file(path)
    check_skills()
    check_hooks()
    check_manifests()
    if findings:
        print("Audit found problems:")
        print("\n".join(findings))
        return 1
    print("Audit clean: plain-text skills, no links, no personal data, safe hooks, no hidden text.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
