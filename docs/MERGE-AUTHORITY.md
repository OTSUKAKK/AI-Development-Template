# Merge Authority and Evidence Policy — canonical decision table

This document is the authoritative merge decision policy; `AGENTS.md` and `docs/WORKFLOW.md` reference it. Repository-specific, explicitly approved stricter rules still apply. **A prompt cannot create GitHub privileges, grant self-approval, or bypass platform controls.**

## Decision matrix

| Activity | Authority | Preconditions |
| --- | --- | --- |
| Draft specs, Issues, scoped task branches and PRs | Authorized Orchestrator or assigned Worker | Approved scope, least privilege, no secrets |
| Ordinary low-risk PR merge | An authorized integrator with an explicit **recorded standing owner delegation** for that repository (or owner per PR) | Actual required project tests pass on current SHA, independent review, no unresolved blocking issues |
| High-risk PR merge (auth, payments, production data, security, infrastructure, destructive migration, merge/security governance rules, significant scope/cost/privacy changes) | Explicit owner approval **for that change** | Above normal verification plus appropriate project-specific security/recovery checks |
| Formal production release, publication or deployment | Explicit owner approval **for each formal release** | Separate release gates in `docs/RELEASE.md`; merge is not release |
| Exceptional merge of a documentation-only or non-production template-maintenance PR with unavailable checks | Explicit owner approval **for that exact PR/head SHA** | Record the exact scope, missing test/CI/review evidence, possible unverified helper-script behavior and accepted residual risk in the PR. Never call absent checks PASS; production/application code is excluded. Governance/policy changes still count as high-risk and need owner approval. |
| Waive an actual failing deterministic test or use an unavailable CI result as PASS | **Not authorized** | Fix or diagnose instead |

## Default without recorded standing delegation

No Worker or AI may assume it can merge on the owner's behalf. If no specific standing delegation exists, ask for owner approval for each PR. A GitHub write permission only proves ability to call an API, **not** authority to merge. The Orchestrator cannot self-approve its own implementation, and an AI's assertion that a review occurred is not independent evidence.

## Checks and exception handling

1. Check PR head SHA, diff, task scope, required project-specific tests, reviewer independence and current checks. Mark each as PASS / FAIL / NOT RUN / UNKNOWN, with actual links or local command output.
2. Required deterministic tests FAILED: **NOT VERIFIED — DO NOT MERGE**. Unknown or inaccessible checks are **NOT VERIFIED**; do not silently downgrade requirements.
3. If GitHub Actions is unavailable because of account quota or runner access, **do not retry to exhaust quota** or state CI succeeded. Local verification can support review but is not GitHub Actions PASS.
4. The owner can authorize a narrow, documented **documentation-only or non-production template-maintenance** exception for a specific PR and head SHA; the exceptional merge remains **NOT VERIFIED** against each waived gate and cannot become general standing delegation. Any changed helper script with no execution evidence stays **runtime NOT VERIFIED**. Log the actual owner decision, missing checks, known outcomes, accepted residual risk and any missing independent review in the PR; never invent a reviewer or a passing result. Governance/merge-policy changes need explicit owner approval as high-risk changes. This exception does not apply to unverified application/security/production code.
5. No routine delegation or limited exception permits autonomous production release, publication, secret exposure, changing repository protections or high-risk unverified application changes.

## Manual safeguards while CI or main-branch enforcement is unavailable

These are **human/AI operating rules, not GitHub-enforced controls**. Apply them independently when GitHub Actions cannot run or when `main` is unprotected:

1. **No direct `main` writes:** for every AI-authored repository change, create the Issue, fresh `task/<issue-number>-<slug>` branch and PR, inspect its current head SHA/diff, and merge only through the authorized PR path. Do not force-push `main` or use unreviewed admin shortcuts. A Worker with only shared-account write credentials is not automatically authorized to merge.
2. **Honest verification status:** mark each check **PASS**, **FAIL**, **NOT RUN**, **UNKNOWN** (unavailable/inconclusive) or **N/A** (not applicable, with reason). Only real evidence can justify PASS. An absent CI run or a waived test is **NOT RUN/UNKNOWN**, never PASS. In particular, an unexecuted Python helper's runtime behavior is **NOT VERIFIED**, even in a template; template integrity checks are not product tests.
3. **Owner controls important changes:** security, permissions, auth, production data, infra, merge/release policies, costly or destructive work require explicit owner approval for the exact PR. Low-risk routine merges need documented standing delegation **and** required evidence; if CI/review/tests are missing, there is **no automatic merge**. Narrow template/documentation exceptions require a separate owner decision naming the PR/head SHA, missing evidence and accepted residual risk. Formal releases always need their own approval.

If project tests are required for real application code, an exhausted GitHub Actions quota does not waive them. Use an authorized alternative verification path or hold the merge; do not invent a passing CI result. Record any reviewer gap truthfully. Reassess whether to enable stronger technical protections when a repository adds production code or unattended merging.

## Current repository constraints (owner decision — 2026-10-25)

GitHub Free plan/quota currently prevents useful GitHub Actions and protected-main enforcement. Problem #1 (Actions evidence) and problem #2 (branch enforcement) are **DEFERRED**, not resolved. Manual branch/PR discipline, honest check status and explicit owner merge decisions are compensating practices, not equivalent technical enforcement. The owner has approved these three manual safeguards while automated protections remain deferred. No change is requested to shared-account logical Agent-ID behavior (problem #4); the owner operates the sessions. Earlier Issues #9 (task form), #10 (read-only preflight), and #11 (merge authority) were merged; those changes did not fix GitHub Actions quota or branch protection.

Before adopting in a newly created repository, reevaluate these constraints and record a project-specific owner delegation. Do not copy current quota limitations as proof they apply to every future project.
