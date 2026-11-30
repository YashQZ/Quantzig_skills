#!/usr/bin/env python3
"""Lightweight structural check for Agent Skills directories.

This intentionally does not execute skill scripts or validate YAML fully.
Run from the repository root: python scripts/validate_skills.py
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {"templates", ".git", ".github", "scripts"}

def parse_frontmatter(text):
    if not text.startswith("---"):
        return None
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None
    fields = {}
    last_key = None
    for line in parts[1].splitlines():
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if match and not line.startswith((" ", "\t")):
            last_key = match.group(1)
            fields[last_key] = match.group(2).strip().strip("\"'")
        elif last_key and line.strip() and line.startswith((" ", "\t")):
            # Continuation of a multi-line (folded/literal) scalar value.
            fields[last_key] = (fields[last_key] + " " + line.strip()).strip()
    return fields

found = 0
errors = []
for skill_file in ROOT.rglob("SKILL.md"):
    if any(part in EXCLUDED for part in skill_file.relative_to(ROOT).parts):
        continue
    found += 1
    try:
        content = skill_file.read_text(encoding="utf-8")
    except Exception as exc:
        errors.append(f"{skill_file}: cannot read ({exc})")
        continue
    meta = parse_frontmatter(content)
    if meta is None:
        errors.append(f"{skill_file}: missing or malformed YAML frontmatter")
        continue
    for required in ("name", "description"):
        if not meta.get(required):
            errors.append(f"{skill_file}: missing required '{required}' field")
    if meta.get("name") and not re.fullmatch(r"[a-z0-9-]+", meta["name"]):
        errors.append(f"{skill_file}: name should use lowercase letters, numbers and hyphens")

print(f"Found {found} SKILL.md file(s).")
if errors:
    print("\n".join(f"ERROR: {e}" for e in errors))
    sys.exit(1)
if found == 0:
    print("No skills imported yet. This is expected for the starter scaffold.")
else:
    print("Basic structural checks passed. This is not a security or compatibility audit.")
