# Contributing skills

Thank you for contributing to the shared skills catalogue.

## Before proposing a skill

- Prefer an established, maintained upstream skill over writing a new one.
- Confirm that the repository and individual files may be redistributed under their licence.
- Do not copy a skill merely because it is publicly visible.
- Check for suspicious scripts, shell commands, network calls, credential access and unexpected file operations.
- Remove client names, credentials, proprietary schemas, customer data and confidential business logic.
- Keep the skill focused: one clear purpose and a useful description.

## Pull request checklist

For every proposed skill, include:

- [ ] Skill name and short purpose
- [ ] Original source repository and exact upstream path
- [ ] Upstream commit SHA, release or retrieval date
- [ ] Licence and any required attribution/notices
- [ ] Maintainer/owner
- [ ] Supported tools tested (include versions where possible)
- [ ] Example task and expected behaviour
- [ ] Security review of scripts and referenced files
- [ ] Known limitations and dependencies
- [ ] Confirmation that no client-confidential content is included

## Importing upstream skills

1. Review the upstream project and licence.
2. Import the complete skill directory, not just `SKILL.md`, if it uses supporting files.
3. Preserve upstream copyright and licence notices.
4. Avoid silently modifying upstream content. If changes are necessary, document them.
5. Record local changes and the upstream commit in the catalogue.
6. Re-run validation and tool-specific tests after updates.

## Review and approval

A proposed skill should be reviewed by:
- A technical reviewer for correctness and maintainability.
- A security reviewer when scripts, commands or external dependencies are included.
- A repository maintainer for licensing, metadata and catalogue updates.

A skill is not approved for company use until the designated internal owners accept it.
