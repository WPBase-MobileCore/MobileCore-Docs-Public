# Changelog

All notable changes to this documentation repository are recorded here. API contract
changes are additionally documented in [reference/changes.md](reference/changes.md).

## [Unreleased]

### Added

- Add AGENTS, SECURITY, CODEOWNERS, Issue/PR templates, and editor/ignore rules.
- Call the pinned organization documentation workflow alongside the existing verify
  job while retaining the real build, OpenAPI validation, and generated-diff steps.

### Added

- Document Store dependency listing/independent resolution/download, Wish Pool public/member endpoints, developer ownership claim endpoints, store.app/store.wish cards, and category `isDependency`.
- Regenerate the offline HTML after adding the new OpenAPI operations and Postman examples.

### Changed

- Correct R4 Store/Wish contracts: registered Card 2.1 templates and actions, authoritative
  `isMine`/`oauthSubject`, developer claim eligibility, request-hash idempotency conflicts,
  server-side redistribution denial, Verified framework admission, and migration/rollback limits.
- Pin shared documentation CI to immutable `.github` commit
  `39af0970e6da9e59f364f60a43734b26b0b9ac8d`.
- Expand README with badges, build/test instructions, support scope, publishing,
  contribution, and licensing information. No generated page or test count is changed.

## 2026.12.20

- Publish the Public Beta reference and `docs-2026.12.20` offline snapshot. See
  [reference/changes.md](reference/changes.md) for API compatibility notes.
