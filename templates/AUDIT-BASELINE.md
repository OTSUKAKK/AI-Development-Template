# Repository Audit Baseline — TARGET PROJECT ONLY

> Template for a **dated snapshot**; do not treat this file as an actual audit or a live task ledger. Copy/adapt it only after inspecting the target repository. GitHub Issues remain authoritative.

## Provenance and scope

- Target repository: `owner/repo`
- Repo classification: template-only / existing app / fork / independent upstream copy
- Audit started/completed at (timezone): `YYYY-MM-DD HH:MM`
- Audited default branch and exact commit SHA: `<sha>`
- Template integration source revision if any: `<sha>`
- Audit coverage: `FULL relative to accessible scope / PARTIAL`
- Author/Agent-ID: `<id>`
- Owner vision/scope approval reference: `<link or DRAFT-NOT-APPROVED>`
- Authorization and data-access limits: `<actual>`

## Evidence coverage matrix

| Area | Observed sources and SHA/PR references | Assessed / PARTIAL / NOT ASSESSED | Risks and gaps |
| --- | --- | --- | --- |
| Code structure and dependencies | | | |
| Existing product spec and decisions | | | |
| GitHub Issues, PRs and branches | | | |
| Tests/CI and actual results (PASS/FAIL/NOT RUN/UNKNOWN) | | | |
| Security/privacy/secrets handling (do not expose secrets) | | | |
| Release/deploy/backups/rollback | | | |
| Existing governance, licenses/upstream | | | |

## Audit outcome and GitHub backlog (links only, no copied live status)

- Confirmed actionable findings: `<count>`
- Linked pre-existing Issues / PRs: `<count and links>`
- New TRIAGED improvement Issues created: `<count and links>`
- New PROPOSED investigation Issues created: `<count and links>`
- Not posted (permission/quota): `<count; clearly NOT POSTED>`
- Outstanding evidence gaps / owner decisions: `<short list>`
- Key dependencies / priority order (P0→P3): `<Issue links>`
- First candidate READY batch (not automatically dispatched): `<Issue links>`

## Acceptance and next check

- Was the target repo fully accessible? `YES / PARTIAL with details`
- Evidence sources retained as links/references: `<links>`
- Owner acknowledgement (if required): `<link / pending>`
- Delta audit trigger: `major merge / architecture changes / incident / milestone / owner request`
