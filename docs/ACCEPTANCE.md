# Acceptance and Quality Gate Policy

## Separate states

- `DRAFT` — a product specification/approval draft, not a dispatchable Issue state
- `PROPOSED` — backlog investigation/hypothesis; evidence or owner decision still needed, not a confirmed bug
- `TRIAGED` — evidence-backed, deduplicated and prioritized Issue backlog, unassigned and not dispatchable
- `READY` — owner-approved direction/scope, dependencies, acceptance, branch, base SHA, Worker/reviewer and available execution mode confirmed
- `IN_PROGRESS` — work underway
- `BLOCKED` — missing input, failing dependency or access
- `IN_REVIEW` — PR submitted
- `VERIFIED` — actual acceptance evidence and independent review accepted
- `MERGED` — merged into target branch
- `RELEASED` — deployed/available after human approval

Only `PROPOSED`, `TRIAGED`, `READY`, `IN_PROGRESS`, `BLOCKED` and `IN_REVIEW` are pre-merge `Task-State` form values. `VERIFIED`, `MERGED` and `RELEASED` are distinct outcome/evidence records, not automatic consequences of closing a GitHub Issue. `DRAFT` is for unapproved specs. GitHub's native open/closed state is not proof of verification. `TRIAGED` backlog records do not require an Agent-ID, task branch or reviewer assignment until promotion to READY.

A complete initial audit creates backlog Issues **before** selecting a ready batch; it does not authorize implementation, test runs, merge or release. See `docs/REPOSITORY-AUDIT.md`.

## Minimum PR gates

1. Exact issue goal, scope and interface adherence checked.
2. Project-specific build/lint/static checks run where applicable.
3. New/changed unit and integration tests pass; relevant regression checks pass.
4. Security/privacy implications and dependencies reviewed.
5. Independent human/AI-assisted reviewer gives an evidence-based decision.
6. Required human release/deployment approval is recorded separately.

**No evidence = NOT VERIFIED.** A claimed pass in a chat message is not a test result. The starter GitHub Actions workflow only validates the *template*, not your future product. Add real tests before enabling feature PRs.

## High-risk work

Authentication, payment flows, authorization, production data access, infrastructure and public deployment require specially scoped tests and explicit owner authorization. Automated checks reduce but do not eliminate vulnerabilities.

## Thresholds

Set project-specific coverage, performance, security severity and flaky-test policies in architecture/project specs. Avoid meaningless global percentage targets.
