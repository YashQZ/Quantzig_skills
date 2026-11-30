# Installation

How to install the skills in this repository into supported environments.

**Status note:** these are reference instructions assembled from each tool's documented skills
locations and the `skills.sh` installer. They have not yet been verified end-to-end in the team's
environments — confirm on one machine before rolling out, and update this file with findings.

## Common prerequisites

- Git access to this repository.
- For `web-design-guidelines` only: outbound HTTPS access to `raw.githubusercontent.com` at
  runtime.

## Option A — `skills` CLI (recommended for multi-tool installs)

The [`skills`](https://skills.sh/) installer knows each supported agent's discovery directory:

```bash
# Install everything from an upstream collection
npx skills add vercel-labs/agent-skills
npx skills add anthropics/skills
npx skills add supabase/agent-skills

# Or install a single skill from this repository checkout
npx skills add ./frontend/frontend-design
npx skills add ./frontend/react-best-practices
npx skills add ./frontend/composition-patterns
npx skills add ./backend/supabase-postgres-best-practices
```

Use `-a <agent>` to target a specific host (`claude`, `codex`, `cursor`, `windsurf`,
`github-copilot`, ...) and `-g` for a global install. Run `npx skills add --help` for the current
flag set — the CLI evolves quickly.

## Option B — manual copy

Each skill is a self-contained directory. Copy the whole directory (not just `SKILL.md`) into the
host's skills location.

### Claude Code

```bash
# Personal (all projects)
cp -r frontend/frontend-design ~/.claude/skills/
cp -r frontend/react-best-practices ~/.claude/skills/
cp -r frontend/web-design-guidelines ~/.claude/skills/
cp -r frontend/composition-patterns ~/.claude/skills/
cp -r backend/supabase-postgres-best-practices ~/.claude/skills/

# Project-level
cp -r frontend/frontend-design /path/to/project/.claude/skills/
```

Skills are then available automatically; check with `/help` or by asking the agent to list skills.

### Codex / ChatGPT (Codex CLI)

```bash
npx skills add ./frontend/frontend-design -a codex
```

Or copy the skill directory into Codex's skills location for your version (confirm the path for
your Codex release — it changed across versions). Plugin-style installs are also possible via
`codex plugin marketplace add`.

### Windsurf / Devin

```bash
# Project-level (commit into the target repo)
cp -r frontend/frontend-design /path/to/project/.devin/skills/

# User-level (all projects)
cp -r frontend/frontend-design ~/.config/devin/skills/
```

### Cursor

```bash
cp -r frontend/frontend-design /path/to/project/.cursor/skills/
```

Or use the Cursor plugin/marketplace mechanism for upstream collections.

### GitHub Copilot (VS Code / CLI)

```bash
npx skills add ./frontend/frontend-design -a github-copilot
```

## Verifying an install

1. Confirm the directory contains `SKILL.md` plus its supporting files (`rules/`, `references/`,
   `NOTICE.md`, `LICENSE*`).
2. Start the host tool and ask it to list or use the skill (e.g. "review this component for React
   performance issues" for `vercel-react-best-practices`).
3. Record the outcome in `SKILLS-CATALOG.md` under **Tools tested** / **Test date and outcome**,
   and move the skill from *In review* to *Approved* only after a successful run.

## Updating imported skills

Skills are vendored snapshots — they do not auto-update. To refresh:

1. Check the upstream repo for changes since the recorded commit (`SOURCES.md`).
2. Re-copy the complete upstream skill directory at the new commit.
3. Re-apply local additions (`NOTICE.md` for Vercel skills, `LICENSE` for the Supabase skill).
4. Update the commit SHA and retrieval date in `SKILLS-CATALOG.md` and `SOURCES.md`.
5. Re-run `python scripts/validate_skills.py` and re-test in each approved host.
