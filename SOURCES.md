# Upstream sources

Starting points for discovering existing skills. These links are discovery sources, not blanket permission
to copy or redistribute every file in those repositories.

- Skills directory: https://skills.sh/
- Anthropic skills repository: https://github.com/anthropics/skills
- Vercel agent skills repository: https://github.com/vercel-labs/agent-skills
- GitHub Agent Skills topic: https://github.com/topics/agent-skills

## Sources imported into this repository

| Upstream repository | Licence | Used for | Upstream commit at import |
|---|---|---|---|
| https://github.com/anthropics/skills | Apache-2.0 (per-skill `LICENSE.txt`) | `frontend/frontend-design` | `e4bb5d960d87126ff3b3a8af1a104b7db67560ba` (2026-11-17) |
| https://github.com/vercel-labs/agent-skills | MIT (declared in upstream README; no LICENSE file) | `frontend/react-best-practices`, `frontend/web-design-guidelines`, `frontend/composition-patterns` | `1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62` (2026-11-17) |
| https://github.com/supabase/agent-skills | MIT (LICENSE at repo root) | `backend/supabase-postgres-best-practices` | `c9be0e931b7930f7d02126d04774d904c381e7d7` (2026-11-17) |
| https://github.com/emilkowalski/skills | MIT (LICENSE at repo root) | `frontend/emil-design-eng` | `64eb3deb9a5fbfa041faf783e0bc3fd635872e9c` (2026-11-17) |

Runtime dependency (fetched at execution time by `web-design-guidelines`, not vendored):
https://github.com/vercel-labs/web-interface-guidelines — MIT (LICENSE file present).

## Reviewed, not yet imported

- https://github.com/mattpocock/skills — MIT (`code-review`, `tdd` candidates)
- https://github.com/vaquarkhan/data-engineering-agent-skills — MIT (`dbt-and-analytics-engineering` candidate; community-maintained)
- https://github.com/prisma/skills — MIT (Prisma-specific candidates)
- https://github.com/mongodb/agent-skills — Apache-2.0 (official MongoDB candidates; stack-dependent)
- https://github.com/neondatabase/agent-skills — Apache-2.0 (official Neon candidates; platform-specific)
- https://github.com/apollographql/skills — MIT (official Apollo/GraphQL candidates; stack-dependent)
- https://github.com/leonxlnx/taste-skill — MIT (community design-skill set; high installs, single author)
- https://github.com/uizze/uizze — MIT (product-company design skills; some reference optional paid Uizze MCP)
- https://github.com/microsoft/azure-skills — MIT (Azure candidates; designed around Azure MCP Server)
- https://github.com/obra/superpowers — pending separate evaluation (plugin/workflow system)

Always inspect the licence applying to the exact repository and skill. Preserve notices and attribution.
Record the exact commit SHA or release used so the imported copy can be audited and updated.
