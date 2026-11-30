# Agent Skills Library — 2-minute pitch

**What it is:** a curated, version-controlled catalogue of reusable "agent skills" — packaged
instructions that make AI coding tools (Claude Code, Cursor, Codex, Copilot, Devin) follow proven
engineering practices instead of generic advice. One install, every engineer gets the same
best-practice baseline.

**The problem it solves:** today every engineer prompts AI tools ad-hoc and gets inconsistent
output. Frontend code ships without accessibility checks, backend queries miss indexing and RLS
rules, and nobody can audit what guidance the agent was given. Meanwhile, Anthropic, Vercel,
Supabase and other top teams have already published this expertise as open-source skills — we just
haven't imported it.

**What's inside (vetted imports, verified byte-identical to upstream):**

| Category | Skills today | Source |
|---|---|---|
| Frontend | `frontend-design` (visual design), `react-best-practices` (40+ perf rules), `web-design-guidelines` (100+ a11y/UX rules), `composition-patterns` (React architecture), `emil-design-eng` (UI polish/animation) | Anthropic, Vercel, Emil Kowalski |
| Backend | `supabase-postgres-best-practices` (schema, RLS, indexes, query perf) | Supabase |

**Why this is governance, not copy-paste:** every skill records its upstream repo, commit SHA,
licence, and security review in `SKILLS-CATALOG.md`. We evaluated ~25 candidates and rejected the
risky ones — community repos with unverifiable authorship, skills that phone home at runtime,
skills requiring paid MCP hooks. `SECURITY.md` and `COMPATIBILITY.md` document the review criteria.
Nothing enters the catalogue without a licence we can redistribute.

**Cost & risk:** zero spend — all skills are MIT/Apache-2.0, documentation-only (no executable
scripts), and vendored locally so nothing leaves the network. The one flagged exception
(`web-design-guidelines` fetches its rulebook from GitHub at runtime) is documented and optional.

**Works where our teams work:** Claude Code, Cursor, Codex, Copilot, Windsurf/Devin — install per
tool in `INSTALLATION.md`. (ChatGPT web chat has no skills support; content can be used as Custom
GPT instructions instead.)

**Status & ask:** skills are imported, licence-checked and structurally validated — status
**"In review"**, not yet approved. The ask is a **pilot**: pick 2-3 volunteers, runtime-test the
skills in their daily tools for a week, then approve the catalogue for team rollout.

**Next after pilot:** testing (`webapp-testing`), code quality (`code-review`), data engineering
(official dbt/Dagster/Airflow skills), DevOps (official Terraform skills) — all already identified
and queued in `SKILLS-CATALOG.md`.
