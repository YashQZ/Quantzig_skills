# Security and confidentiality

This repository is intended for reusable, non-client-specific skills.

## Never commit

- Client or customer data, sample extracts or production records.
- Credentials, API keys, tokens, certificates or connection strings.
- Client-specific schemas, proprietary business rules or internal architecture unless explicitly approved.
- Personal data or confidential project documents.
- Unreviewed executable scripts or binaries.

## Review imported skills

Before use, inspect every file, especially scripts and shell commands. Understand:
- Files read, created, modified or deleted.
- Network destinations and data sent externally.
- Environment variables and credential access.
- Package installation and execution behaviour.
- Required permissions and tool capabilities.

Run tests in an approved, non-production environment. Follow company security policies and approved AI-tool settings.
Report suspected secrets or unsafe behaviour through the company's established security process.
