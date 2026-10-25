# AI Task — Issue template reference

## Baseline audit intake / backlog stage

If an Orchestrator's first-run repo audit finds this improvement (see `docs/REPOSITORY-AUDIT.md`), record `Audit-Source-SHA`, actual `Audit-Evidence`, status **CONFIRMED vs UNVERIFIED**, priority `P0`–`P3`, impact/risk and related existing Issues/PRs. Publish the Issue as **TRIAGED** only for a confirmed actionable finding; use **PROPOSED** for evidence-gathering investigations. Initial `Agent-ID: UNASSIGNED`, `Execution-Mode: QUEUED`, `Launcher: none`, `Activation-State: NOT_STARTED`, `Branch: pending`, `Base-SHA: pending` are valid for backlog. Do not claim a branch/Worker has been launched. Issue title and acceptance should each refer to one separable outcome.

Before promoting to READY, confirm owner-approved scope/vision, dependencies, Agent-ID, execution mode/launcher, reviewer, scoped paths, real branch and full 40-character Base-SHA. Only READY Issues can be dispatched. Audit snapshot is non-authoritative; the Issue body is the canonical current contract.

**Goal:** [One independently verifiable outcome]  
**Assigned operator/agent:** [GitHub username, agent ID or Unassigned]  
**Risk:** low / medium / high  
**Priority:** P0 / P1 / P2 / P3  
**Audit source SHA / evidence:** [actual audited ref and findings, or none]  
**Backlog state:** PROPOSED / TRIAGED / READY / IN_PROGRESS / BLOCKED / IN_REVIEW  
**Depends on:** [Issue #...]  
**Base commit / spec version:** [SHA / link]  
**Agent-ID:** [confirmed logical session ID]  
**Instruction-Revision:** [1 or later current revision]  
**Vision-Revision / milestone:** [approved revision / milestone]  
**Independent reviewer:** [different Agent-ID/operator]

## Context

[Relevant product / interface contract links]

## Allowed and forbidden changes

- Allowed paths: `[paths]`
- Forbidden paths: `[paths]`

## Acceptance criteria

- [ ] [Observable behavior]
- [ ] [Tests to add / run]
- [ ] [Integration compatibility]

## Verification commands

```text
[Project-specific build / lint / unit / integration tests]
```

## Deliverables

- Feature branch and PR (or reviewable patch if operator cannot write to GitHub)
- Tests and actual results
- Completed `templates/HANDOFF.md`

## Escalation

[Retry budget; high-risk approval and blocker owner]

## Contract completion before dispatch

Use the canonical `.github/ISSUE_TEMPLATE/ai-task.yml` field names. Specify `Execution-Mode`, `Launcher`, `Activation-State`, `Run-Reference`, `Task-State`, `Vision-Revision`, `Reviewer`, `Branch` and `Base-SHA` explicitly. A new Issue starts without its number; keep Agent-ID/Branch/Base-SHA pending during backlog PROPOSED/TRIAGED, then update assignment, Branch and Base-SHA before marking it READY. Use `scripts/validate_issue.py` on a locally saved Issue body before delegation. Text validation does not replace actual permission, ACK, or CI evidence.
