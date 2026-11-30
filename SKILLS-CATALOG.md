# Skills catalogue

This is the discovery and approval index. Imported skills are recorded with their upstream
provenance; candidates remain listed until imported or rejected. See `INSTALLATION.md` for
per-environment setup and `COMPATIBILITY.md` for the compatibility assessment.

## Imported skills

| Category | Skill (local path) | Upstream source | Licence | Status |
|---|---|---|---|---|
| Frontend | [frontend-design](frontend/frontend-design/) | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 | In review |
| Frontend | [react-best-practices](frontend/react-best-practices/) | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | MIT | In review |
| Frontend | [web-design-guidelines](frontend/web-design-guidelines/) | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | MIT | In review |
| Frontend | [composition-patterns](frontend/composition-patterns/) | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | MIT | In review |
| Frontend | [emil-design-eng](frontend/emil-design-eng/) | [emilkowalski/skills](https://github.com/emilkowalski/skills) | MIT | In review |
| Backend | [supabase-postgres-best-practices](backend/supabase-postgres-best-practices/) | [supabase/agent-skills](https://github.com/supabase/agent-skills) | MIT | In review |

> Status "In review" means imported and structurally validated, but not yet tested at runtime in the
> team's tools and not yet approved for company use. See the records below.

## Skill records

### frontend-design

- **Name:** frontend-design
- **Purpose:** Guidance for distinctive, intentional visual design when building new UI or reshaping
  an existing one: aesthetic direction, typography, avoiding templated-looking output.
- **Category:** Frontend
- **Upstream repository:** https://github.com/anthropics/skills
- **Upstream path:** `skills/frontend-design`
- **Commit/release:** `e4bb5d960d87126ff3b3a8af1a104b7db67560ba` (repo HEAD, retrieved 2026-11-17)
- **Licence:** Apache-2.0 (`LICENSE.txt` included in the upstream skill directory)
- **Maintainer:** Anthropic
- **Dependencies / scripts:** None. Directory contains `SKILL.md` and `LICENSE.txt` only.
- **Tools tested:** `scripts/validate_skills.py` structural check only. Runtime testing in Claude
  Code, Codex and team IDEs is pending.
- **Test date and outcome:** 2026-11-17 — structure valid; runtime behaviour untested.
- **Known limitations:** Documentation-style skill; quality of outcome depends on the host agent's
  design ability. No scripts to audit.
- **Local modifications:** None.

### vercel-react-best-practices

- **Name:** vercel-react-best-practices (directory: `react-best-practices`)
- **Purpose:** React and Next.js performance optimisation rules from Vercel Engineering; 40+ rules
  across 8 categories prioritised by impact (waterfalls, bundle size, server-side, data fetching,
  re-renders, rendering, micro-optimisations).
- **Category:** Frontend
- **Upstream repository:** https://github.com/vercel-labs/agent-skills
- **Upstream path:** `skills/react-best-practices`
- **Commit/release:** `1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62` (repo HEAD, retrieved 2026-11-17);
  upstream `metadata.json` version 1.0.0 (January 2026)
- **Licence:** MIT, declared in upstream `README.md`. No `LICENSE` file exists upstream; see
  `NOTICE.md` in the skill directory.
- **Maintainer:** Vercel Labs / Vercel Engineering
- **Dependencies / scripts:** No executable scripts. Ships `SKILL.md`, `AGENTS.md` (~108 KB merged
  rules document), `README.md`, `metadata.json`, and `rules/` (72 Markdown rule files).
- **Tools tested:** `scripts/validate_skills.py` structural check only. Runtime testing pending.
- **Test date and outcome:** 2026-11-17 — structure valid; runtime behaviour untested.
- **Known limitations:** React/Next.js-specific; some rules assume the Next.js toolchain.
- **Local modifications:** Added `NOTICE.md` (attribution + declared-licence record). Upstream files
  unmodified.

### web-design-guidelines

- **Name:** web-design-guidelines
- **Purpose:** Reviews UI code against Web Interface Guidelines: 100+ rules covering accessibility,
  focus states, forms, animation, typography, images, performance, navigation, theming, touch and
  i18n.
- **Category:** Frontend
- **Upstream repository:** https://github.com/vercel-labs/agent-skills
- **Upstream path:** `skills/web-design-guidelines`
- **Commit/release:** `1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62` (repo HEAD, retrieved 2026-11-17);
  upstream `metadata.json` version 1.0.0
- **Licence:** MIT, declared in upstream `README.md`. No `LICENSE` file exists upstream; see
  `NOTICE.md` in the skill directory.
- **Maintainer:** Vercel Labs
- **Dependencies / scripts:** No bundled scripts. **Runtime network dependency:** the skill instructs
  the agent to `WebFetch` the rule set from
  `https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md`
  at each run (that repository is MIT-licensed). Rules are not pinned to a commit and can change
  between runs; requires outbound network access to GitHub at execution time.
- **Tools tested:** `scripts/validate_skills.py` structural check only. Runtime testing pending.
- **Test date and outcome:** 2026-11-17 — structure valid; runtime behaviour untested.
- **Known limitations:** Runtime fetch means the audited rule set is not version-pinned (supply-chain
  consideration recorded in `NOTICE.md`); requires a host agent with a web-fetch capability.
- **Local modifications:** Added `NOTICE.md`. Upstream files unmodified.

### vercel-composition-patterns

- **Name:** vercel-composition-patterns (directory: `composition-patterns`)
- **Purpose:** React composition patterns that scale — compound components, state lifting,
  dependency-injected context, avoiding boolean-prop proliferation; includes React 19 API notes.
- **Category:** Frontend
- **Upstream repository:** https://github.com/vercel-labs/agent-skills
- **Upstream path:** `skills/composition-patterns`
- **Commit/release:** `1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62` (repo HEAD, retrieved 2026-11-17);
  upstream `metadata.json` version 1.0.0
- **Licence:** MIT, declared in upstream `README.md`. No `LICENSE` file exists upstream; see
  `NOTICE.md` in the skill directory.
- **Maintainer:** Vercel Labs
- **Dependencies / scripts:** No executable scripts. Ships `SKILL.md`, `AGENTS.md`, `README.md`,
  `metadata.json`, and `rules/` (Markdown rule files).
- **Tools tested:** `scripts/validate_skills.py` structural check only. Runtime testing pending.
- **Test date and outcome:** 2026-11-17 — structure valid; runtime behaviour untested.
- **Known limitations:** React-specific.
- **Local modifications:** Added `NOTICE.md`. Upstream files unmodified.

### emil-design-eng

- **Name:** emil-design-eng
- **Purpose:** Emil Kowalski's design-engineering philosophy for UI polish: component design,
  animation decisions (transitions vs keyframes, curves and durations), press/hover states, popover
  origin, tooltip timing, clip-path techniques and drag details — the "invisible details" layer on
  top of the layout/aesthetics guidance in `frontend-design` and the rule-based review in
  `web-design-guidelines`.
- **Category:** Frontend
- **Upstream repository:** https://github.com/emilkowalski/skills
- **Upstream path:** `skills/emil-design-eng`
- **Commit/release:** `64eb3deb9a5fbfa041faf783e0bc3fd635872e9c` (repo HEAD, retrieved 2026-11-17)
- **Licence:** MIT (`LICENSE` at upstream repository root; copied into the skill directory —
  see Local modifications)
- **Maintainer:** Emil Kowalski (design engineer, formerly Vercel and Linear). Repository has
  ~57.5K GitHub stars and is actively maintained.
- **Dependencies / scripts:** None. The upstream skill directory contains `SKILL.md` only — no
  scripts, no network fetches, no runtime dependencies.
- **Tools tested:** `scripts/validate_skills.py` structural check only. Runtime testing pending.
- **Test date and outcome:** 2026-11-17 — structure valid; runtime behaviour untested.
- **Known limitations:** Single-author skill encoding personal design philosophy — high quality
  but deliberately opinionated. The upstream `SKILL.md` includes an "Initial Response" preamble
  that makes the agent introduce itself as carrying Kowalski's craft philosophy; review whether
  that persona framing is acceptable for team use.
- **Local modifications:** Added upstream repo-root `LICENSE` into the skill directory so the MIT
  licence text travels with the skill. No changes to upstream content files.

### supabase-postgres-best-practices

- **Name:** supabase-postgres-best-practices
- **Purpose:** Postgres best practices "for Postgres running anywhere": schema design, migrations,
  RLS policies, indexes, triggers, functions, pg_cron/pgmq, pgvector search, restore/import, and
  diagnosing slow queries, connection exhaustion, locking and bloat.
- **Category:** Backend
- **Upstream repository:** https://github.com/supabase/agent-skills
- **Upstream path:** `skills/supabase-postgres-best-practices`
- **Commit/release:** `c9be0e931b7930f7d02126d04774d904c381e7d7` (repo HEAD, retrieved 2026-11-17);
  upstream `metadata.json` version 1.1.1 (January 2026)
- **Licence:** MIT (LICENSE file at upstream repository root; copied into the skill directory —
  see Local modifications)
- **Maintainer:** Supabase
- **Dependencies / scripts:** No executable scripts. Ships `SKILL.md`, `CHANGELOG.md`, and
  `references/` (34 Markdown rule files).
- **Tools tested:** `scripts/validate_skills.py` structural check only. Runtime testing pending.
- **Test date and outcome:** 2026-11-17 — structure valid; runtime behaviour untested.
- **Known limitations:** Written for general Postgres but includes Supabase-specific notes where
  relevant; value is highest for Postgres-backed services.
- **Local modifications:** Added upstream repo-root `LICENSE` into the skill directory so the MIT
  licence text travels with the skill. No changes to upstream content files.

## Reviewed candidates — pending import

Reviewed during discovery; import deferred (scope was backend + frontend for this phase). All have
acceptable licences for redistribution.

| Category | Candidate | Upstream source | Licence | Notes |
|---|---|---|---|---|
| Testing | `webapp-testing` | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 | Playwright-based webapp testing; contains `scripts/with_server.py` + `examples/` — script security review required before import |
| Testing | `tdd` | [mattpocock/skills](https://github.com/mattpocock/skills) | MIT | Test-driven-development workflow skill |
| Code quality | `code-review` | [mattpocock/skills](https://github.com/mattpocock/skills) | MIT | Two-axis (standards + spec) diff review using parallel sub-agents; references upstream `setup-matt-pocock-skills` for issue-tracker config — works without it, with reduced spec lookup |
| Data engineering | `dbt-and-analytics-engineering` | [vaquarkhan/data-engineering-agent-skills](https://github.com/vaquarkhan/data-engineering-agent-skills) | MIT | Community-maintained (not vendor-official); pure-markdown dbt modelling/test guidance |
| DevOps | `deploy-to-vercel` | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | MIT | Vercel-platform-specific; only useful if the team deploys to Vercel |
| DevOps | `azure-*` skills | [microsoft/azure-skills](https://github.com/microsoft/azure-skills) | MIT | Official and actively maintained, but designed around Azure MCP Server — evaluate only if the team works on Azure |
| Backend | `prisma-*` skills | [prisma/skills](https://github.com/prisma/skills) | MIT | Official Prisma skills (client API, DB setup, CLI); import only if the team uses Prisma |
| Frontend | `react-view-transitions` | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | MIT | View Transition API patterns; optional extra |
| Frontend | `react-native-skills` | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | MIT | React Native guidelines; import if the team ships RN/Expo apps |
| Frontend | `animate`, `review-animations`, `improve-animations`, `choreograph`, `animation-performance`, `apple-design`, `pick-ui-library` | [emilkowalski/skills](https://github.com/emilkowalski/skills) | MIT | Remaining skills from the same repo as `emil-design-eng`; import selectively — some siblings (e.g. `prototype`) use host-specific affordances such as `disable-model-invocation` and visual pickers |
| Frontend | `design-taste-frontend`, `high-end-visual-design`, `minimalist-ui` | [leonxlnx/taste-skill](https://github.com/leonxlnx/taste-skill) | MIT | Very high Skills.sh installs (~790K) but single community author; territory overlaps `emil-design-eng` and `frontend-design` |
| Frontend | `ui-design`, `anti-ui-slop`, `image-to-ui`, `ui-radar`, `uizze-ui` | [uizze/uizze](https://github.com/uizze/uizze) | MIT | Product-company skills; some advertise the optional paid Uizze MCP — review MCP hooks before import |
| Backend | `mongodb-schema-design`, `mongodb-query-optimizer` | [mongodb/agent-skills](https://github.com/mongodb/agent-skills) | Apache-2.0 | Official MongoDB skills; import only if the team uses MongoDB |
| Backend | `neon-postgres`, `neon` | [neondatabase/agent-skills](https://github.com/neondatabase/agent-skills) | Apache-2.0 | Official Neon skills (314K+ installs); Neon-platform-specific (branching, scale-to-zero) — import only if the team uses Neon |
| Backend | `graphql-schema`, `graphql-operations`, `apollo-server` | [apollographql/skills](https://github.com/apollographql/skills) | MIT | Official Apollo skills; import only if the team builds GraphQL APIs |
| Backend | `stripe`, `auth0`, `clerk`, `better-auth`, `firebase` skill packs | official vendor repos on Skills.sh | MIT/Apache-2.0 | All vendor-official and permissively licensed, but stack-specific — evaluate only on confirmed stack fit |

## Rejected candidates

| Candidate | Source | Reason |
|---|---|---|
| `senior-devops`, `devops-automator`, `devops-engineer`, `Devops Cloud Bundle` | borghei/claude-skills, pixel-process-ug/superkit-agents, curiositech/some_claude_skills, mayurrathi/awesome-agent-skills, harmitx7/tribunal-kit | Unverifiable community authorship, persona-style skills of uncertain quality/provenance; not clearly original work |
| `data-engineer-2` and similar conversions | saeed-vayghan/gemini-agent-skills | Auto-converted bundles leaking local filesystem paths; low quality |
| `data-engineering` | henryhawke/skills | Community single-author repo; weaker provenance than the vaquarkhan alternative |
| `*-superpowers` mirrors | skills-shell/superpowers, 101-skills/superpowers, magentosh/superpowers, qu-skills/superpowers, bankai-skills/superpowers, its-a-skill-issue/superpowers | Unofficial mirrors of `obra/superpowers`; provenance risk — evaluate the canonical repo instead |
| `hyperframes-*`, video/avatar skills | heygen-com/hyperframes, prime-skills/runcomfy-agent-skills, gencraft-labs/skills | Video/media generation — outside requested engineering categories |
| `lark-*` skills | open.feishu.cn, larksuite/cli | Feishu/Lark productivity integrations — outside requested categories |
| `ui-taste`, `ios-design` | uizze.sh domain endpoint | Distributed only via the `https://uizze.sh` well-known endpoint — no GitHub source or commit to pin, and an optional paid-MCP tie-in; install directly with `npx skills add https://uizze.sh` if wanted rather than vendoring |
| `rest-api`, `backend-api`, `backend`, `fastapi-python`, `fastapi` | terminalskills/skills, iuliandita/skills, mayanklau/backend-skill, mindrally/skills, ericrisco/rsc-harness | Single-author community backend skills; unverifiable provenance — official vendor skills preferred |
| Community frontend-design variants | roerohan/skills, pymodel/react-frontend-skills, jinsyin/skills, graphland-dev/standard-skills, vadimcomanescu/codex-skills | Community alternatives duplicating already-imported Anthropic/Vercel coverage; weaker provenance |
| `obra/superpowers` | obra/superpowers | Not rejected outright: a heavy plugin/workflow system rather than a portable single skill — needs a separate evaluation before any import |

## Skill record template

For each imported skill, record:

- **Name:**
- **Purpose:**
- **Category:**
- **Upstream repository:**
- **Upstream path:**
- **Commit/release:**
- **Licence:**
- **Maintainer:**
- **Dependencies / scripts:**
- **Tools tested:**
- **Test date and outcome:**
- **Known limitations:**
- **Local modifications:**

## Approval states

- Candidate — discovered, not reviewed.
- In review — technical/licence/security checks underway.
- Approved — reviewed and tested for the stated tools.
- Deprecated — no longer recommended; retained for traceability where appropriate.
