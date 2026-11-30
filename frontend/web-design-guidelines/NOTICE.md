# Attribution notice

- **Skill:** web-design-guidelines
- **Upstream repository:** https://github.com/vercel-labs/agent-skills
- **Upstream path:** `skills/web-design-guidelines`
- **Upstream commit:** 1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62
- **Retrieved:** 2026-11-17
- **Licence:** MIT, as declared in the upstream `README.md` (`## License — MIT`).

The upstream repository does not contain a `LICENSE` file; the MIT licence is declared in its
README. Copyright is held by Vercel, Inc. This notice is not part of the upstream skill; it was
added locally to record provenance and the declared licence. Upstream skill files are otherwise
unmodified.

## Runtime dependency note

At execution time this skill fetches its rule set from
`https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md`
(MIT-licensed, includes a `LICENSE` file in that repository). The fetched content is not pinned to a
commit, so the effective rules can change between runs. This is upstream's intended design; flag it
in security review for environments that require pinned, auditable behaviour.
