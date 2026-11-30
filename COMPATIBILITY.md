# Compatibility assessment

Status: **structural review only**. No imported skill has been executed in any host tool yet.
Per repository policy, do not treat a skill as compatible with a given tool until it has been
installed and exercised there. This document records what is known, what is likely, and what must
be verified.

## Format conformance

All five imported skills follow the Agent Skills convention: a directory containing `SKILL.md`
with YAML frontmatter holding at least `name` and `description`. `scripts/validate_skills.py`
passes on all five (2026-11-17).

Non-standard frontmatter fields observed (all tolerated as unknown keys by conforming parsers,
but verify in each host):

| Field | Found in | Origin |
|---|---|---|
| `license` | frontend-design, composition-patterns, supabase-postgres-best-practices | Upstream convention |
| `metadata` block (`author`, `version`, `organization`, `date`, `abstract`) | All Vercel + Supabase skills | Vendor metadata extension |
| `metadata.argument-hint` | web-design-guidelines | Claude Code-style argument hint |

## Portability notes per skill

| Skill | Executable scripts | Runtime network access | Agent feature dependencies | Portability notes |
|---|---|---|---|---|
| frontend-design | None | None | None | Fully portable documentation skill |
| vercel-react-best-practices | None | None | None | Ships `AGENTS.md` (~108 KB). Some hosts auto-load `AGENTS.md` as repo instructions if a skill dir is placed in a project root — install into the skills directory, not the repo root, to avoid double-loading |
| web-design-guidelines | None | **Required** — fetches rules from `raw.githubusercontent.com` on every run | Needs a working web-fetch capability in the agent | Rules unpinned; blocked in offline/proxied environments. Not usable where outbound GitHub access is restricted |
| vercel-composition-patterns | None | None | None | Ships `AGENTS.md` — same placement caveat as above |
| supabase-postgres-best-practices | None | None | None | Fully portable documentation skill |

## Host support (to verify — not tested)

| Host | Skills mechanism | Expected | Verified? |
|---|---|---|---|
| Claude Code | `~/.claude/skills/`, `.claude/skills/`, plugin marketplaces | High — Anthropic format origin; all skills should load | No — pending runtime test |
| ChatGPT / Codex | `npx skills add -a codex`, plugin marketplaces | Medium-high — skills.sh lists Codex as supported; multi-line frontmatter and `metadata` blocks should parse but are unverified | No |
| Windsurf / Devin | `.devin/skills/` (project), `~/.config/devin/skills/` (user) | Medium — skills.sh lists Windsurf; confirm discovery path used by the team's version | No |
| Cursor | `.cursor/skills/`, marketplace/plugins | Medium — listed on skills.sh | No |
| GitHub Copilot (VS Code / CLI) | `npx skills add -a github-copilot`, plugin system | Medium — listed on skills.sh | No |

## Known constraints

- **Windows vs POSIX:** all imported skills are documentation-only, so there are no shell-script
  portability issues in this batch. Future imports containing scripts (e.g. the pending
  `webapp-testing` candidate, which needs Python + Playwright) must be re-assessed per OS.
- **Update path:** skills were vendored at the commits recorded in `SKILLS-CATALOG.md`; they do not
  auto-update. `web-design-guidelines` is the exception by design — its rules are fetched live
  upstream on every run.
- **Name collisions:** Vercel skills use the `vercel-` prefix in their frontmatter `name`
  (`vercel-react-best-practices`, `vercel-composition-patterns`); directory names are unchanged.
  `web-design-guidelines` and `frontend-design` are unprefixed — check for conflicts with other
  installed skill packs.
