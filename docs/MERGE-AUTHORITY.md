# Merge Authority and Evidence Policy — canonical decision table

This document is the authoritative merge decision policy; `AGENTS.md` and `docs/WORKFLOW.md` reference it. Repository-specific, explicitly approved stricter rules still apply. **A prompt cannot create GitHub privileges, grant self-approval, or bypass platform controls.**

## Decision matrix

| Activity | Authority | Preconditions |
| --- | --- | --- |
| Draft specs, Issues, scoped task branches and PRs | Authorized Orchestrator or assigned Worker | Approved scope, least privilege, no secrets |
| Ordinary low-risk PR merge | An authorized integrator with an explicit **recorded standing owner delegation** for that repository (or owner per PR) | Actual required project tests pass on current SHA, independent review, no unresolved blocking issues |
| High-risk PR merge (auth, payments, production data, security, infrastructure, destructive migration, significant scope/cost/privacy changes) | Explicit owner approval **for that change** | Above normal verification plus appropriate project-specific security/recovery checks |
| Formal production release, publication or deployment | Explicit owner approval **for each formal release** | Separate release gates in `docs/RELEASE.md`; merge is not release |
| Waive an unavailable GitHub Actions check on an exceptionally low-risk documentation-only PR | Explicit owner approval **for that exact PR/head SHA** | Transparent local commands/results, independent review where available, reason/check evidence, residual risk and exception posted in PR; label NOT VERIFIED and NOT a passing CI result |
| Waive an actual failing deterministic test or use an unavailable CI result as PASS | **Not authorized** | Fix or diagnose instead |

## Default without recorded standing delegation

No Worker or AI may assume it can merge on the owner's behalf. If no specific standing delegation exists, ask for owner approval for each PR. A GitHub write permission only proves ability to call an API, **not** authority to merge. The Orchestrator cannot self-approve its own implementation, and an AI's assertion that a review occurred is not independent evidence.

## Checks and exception handling

1. Check PR head SHA, diff, task scope, required project-specific tests, reviewer independence and current checks. Mark each as PASS / FAIL / NOT RUN / UNKNOWN, with actual links or local command output.
2. Required deterministic tests FAILED: **NOT VERIFIED — DO NOT MERGE**. Unknown or inaccessible checks are **NOT VERIFIED**; do not silently downgrade requirements.
3. If GitHub Actions is unavailable because of account quota or runner access, **do not retry to exhaust quota** or state CI succeeded. Local verification can support review but is not GitHub Actions PASS.
4. The owner can request a narrow, documented **documentation-only** exception for a specific PR and head SHA; the exceptional merge remains **UNVERIFIED** against the waived gate and cannot be used as precedent. Log decision, absent checks, local evidence, exact risk and reviewer limitation in PR comments. If independent review is not available, record that separately rather than claiming it happened.
5. No routine delegation or limited exception permits autonomous production release, publication, secret exposure, changing repository protections or high-risk unverified application changes.

## Current repository constraints (owner decision — 2026-10-25)

GitHub Free plan/quota currently prevents useful GitHub Actions and protected-main enforcement. Problem #1 (Actions evidence) and problem #2 (branch enforcement) are **DEFERRED**, not resolved. Manual branch/PR discipline and evidence-backed local tests are compensating practices, not equivalent technical enforcement. No change is requested to shared-account logical Agent-ID behavior (problem #4); the owner operates the sessions. Continue with issues #9 (task form), #10 (read-only preflight), and #11 (merge authority) without claiming new CI/branch protection.

Before adopting in a newly created repository, reevaluate these constraints and record a project-specific owner delegation. Do not copy current quota limitations as proof they apply to every future project.
