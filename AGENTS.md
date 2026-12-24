# Agent guide for MobileCore-Docs-Public

Read this file, [README.md](README.md), [CONTRIBUTING.md](CONTRIBUTING.md), and the
affected `reference/` page before editing. Check `main`, open PRs, and recent Actions
for concurrent changes.

## Project structure

- `reference/*.md`: authored Chinese reference content.
- `openapi.json`, `postman.json`, `examples.http`: public machine-readable inputs.
- `build.py`: deterministic static-site generator; writes tracked `docs/`.
- `validate.py`: OpenAPI/schema validation; current CI runs it on `openapi.json`.
- `.github/workflows/verify.yml`: real local-equivalent checks plus shared CI caller.

## Build and validate

```text
python -m pip install -r requirements.txt
python build.py
python validate.py openapi.json
git diff --exit-code -- docs
```

Regenerate `docs/` only through the generator and review the resulting diff. Do not
hand-edit generated HTML or claim build success without running the commands. The
shared docs workflow supplements rather than replaces the repository's real steps.

## Constraints

- Content must be publicly distributable and use synthetic examples only.
- Preserve OpenAPI operation identity, access policies, relative links, offline
  readability, narrow-screen behavior, and the absence of remote trackers/fonts.
- Do not invent test counts, deployment status, deprecation dates, or device support.
- Keep the existing verification steps when changing CI. Report third-party network
  failures separately from content validation.
- Current documentation is CC BY 4.0; do not change LICENSE or retroactively relicense
  historical snapshots.

## Safety and delivery

Never commit credentials, tokens, signed requests, personal data, private server
configuration, or local environments. Use a dedicated branch and focused commits.
Do not publish Releases, deploy production, or force-push shared branches without
explicit authorization. Report changed source/generated files, commands and results,
Actions URLs, compatibility impact, and unrun checks in the final handoff.
