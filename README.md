# Quantzig AI Skills

A curated, version-controlled catalogue of reusable agent skills for engineering teams.

This repository is a **starter scaffold**. It includes governance, cataloguing, contribution
guidance and a validation helper. The skill directories are intentionally placeholders:
review and import the upstream skill files before treating any skill as approved for company use.

## Goals

- Reuse proven skills instead of reinventing them.
- Make approved skills easy to discover and use across compatible AI coding tools.
- Track upstream source, licence, version, owner and validation status.
- Keep client-confidential material out of shared skills.

## Repository layout

```text
quantzig-ai-skills/
├── frontend/
│   ├── frontend-design/
│   ├── react-best-practices/
│   └── web-design-guidelines/
├── backend/
├── testing/
├── data-engineering/
├── devops/
├── code-quality/
├── templates/
├── scripts/
├── CONTRIBUTING.md
├── SKILLS-CATALOG.md
├── SOURCES.md
└── SECURITY.md
```

## What counts as a skill?

Use the Agent Skills convention: a skill is a directory containing a `SKILL.md` file.
The file starts with YAML frontmatter containing at least `name` and `description`.
Optional supporting files can include `references/`, `scripts/` and `assets/`.

## Getting started

1. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).
2. Review the candidates in [SKILLS-CATALOG.md](SKILLS-CATALOG.md).
3. Check the upstream repository's licence and exact skill contents.
4. Import the complete skill directory, preserving its licence and notices.
5. Record its source, version/commit, licence and test status in the catalogue.
6. Run `python scripts/validate_skills.py` before raising a pull request.

## Compatibility

The Agent Skills format is designed to be portable, but compatibility is not automatic.
Tool support, skill discovery paths, frontmatter handling, scripts and permissions vary.
Test each approved skill in the exact ChatGPT/Codex, Claude and IDE products used by the team.
Do not assume that a skill installed in one product is automatically available in another.

## Status

This is an initial internal proposal, not an official Quantzig policy or an approved company repository.
Obtain the appropriate internal approval before publishing or adding company/client material.
