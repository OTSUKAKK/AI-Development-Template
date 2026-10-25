## Related task / spec

Closes #...  
Task branch: `task/<issue-number>-<short-slug>`  
Accountable agent/operator: ...  
Base SHA: ...  
Independent reviewer: ...  
Relevant spec/contract: ...

## Change summary and scope

- [ ] Fresh task branch; no direct `main` changes
- [ ] Overlapping active paths resolved or sequenced
- [ ] Changed only permitted paths
- [ ] Contract change discussed / approved if applicable

## Verification evidence

| Check | PASS / FAIL / NOT RUN / N/A | Command / log URL |
| --- | --- | --- |
| Build | NOT RUN | ... |
| Lint / typecheck | NOT RUN | ... |
| Unit / integration | NOT RUN | ... |
| E2E / regression | NOT RUN | ... |
| Security / dependency | NOT RUN | ... |

## Risk, limitations and rollback

[Security implications, migration, remaining work, rollback plan.]

## Merge decision and check availability (do not invent evidence)

- GitHub Actions status: **PASS / FAIL / NOT RUN / UNKNOWN / N/A** — actual run URL or why absent: ...
- Local checks status: **PASS / FAIL / NOT RUN / UNKNOWN / N/A** — command/log or reason: ...
- Unexecuted helper / application-code behavior: **VERIFIED / NOT VERIFIED / N/A** — scope: ...
- Independent review: **DONE (link) / NOT RECORDED** — reviewer identity or explicit gap: ...
- Risk: **low / medium / high** — relevant security, permissions, app/production/merge-policy impact: ...
- Owner merge authority: **standing delegation (link) / explicit per-PR+head-SHA approval (link) / NOT AUTHORIZED**
- Exceptional merge requested? **NO / YES** — missing checks/review, why necessary, exact head SHA, residual risk and explicit owner acceptance: ...

**GitHub Free/manual safeguard:** No direct `main` push, no fake PASS for skipped checks, and high-risk changes require owner approval. A missing CI/check/review does not give automatic merge authority; follow `docs/MERGE-AUTHORITY.md`. Never use a template-maintenance exception to waive real application-code verification.

## Independent review request

Reviewer (not author): ...  
Acceptance criterion checklist: ...

> WARNING: The starter template CI only checks template structure, not product implementation. Required application checks still apply; a narrowly documented template/docs exception needs explicit owner approval for the exact PR/head SHA, with missing evidence marked NOT VERIFIED.
