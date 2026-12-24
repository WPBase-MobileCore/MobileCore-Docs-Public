# Security policy

## Supported versions

Security fixes target the current `main` documentation and the latest published
offline documentation release when practical. Older snapshots are historical
references and may not receive backports. Service vulnerabilities should also be
reported through the responsible service's private channel.

## Reporting a vulnerability

Use [GitHub private vulnerability reporting](https://github.com/WPBase-MobileCore/MobileCore-Docs-Public/security/advisories/new).
If unavailable, contact [@Jimmyxiao2009](https://github.com/Jimmyxiao2009) privately.
Do not open a public issue or PR containing exploit details, credentials, tokens,
personal data, or unpublished service vulnerabilities.

Include the affected page, release or commit, impact, and minimal reproduction using
synthetic data. Maintainers will coordinate disclosure and correction.

## Scope

This repository publishes documentation, OpenAPI, Postman, and HTTP examples. Never
commit production credentials, signed requests, real account data, log dumps, or
private server configuration. CI has read-only repository permissions and must not
receive production secrets. Do not run collection requests against production merely
to validate documentation.
