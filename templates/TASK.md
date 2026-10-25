# AI Task — Issue template reference

**Goal:** [One independently verifiable outcome]  
**Assigned operator/agent:** [GitHub username, agent ID or Unassigned]  
**Risk:** low / medium / high  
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

Use the canonical `.github/ISSUE_TEMPLATE/ai-task.yml` field names. Specify `Execution-Mode`, `Launcher`, `Activation-State`, `Run-Reference`, `Task-State`, `Vision-Revision`, `Reviewer`, `Branch` and `Base-SHA` explicitly. A new Issue starts without its number; update its Branch and Base-SHA before marking it READY. Use `scripts/validate_issue.py` on a locally saved Issue body before delegation. Text validation does not replace actual permission, ACK, or CI evidence.
