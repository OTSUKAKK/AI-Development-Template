# Initial Repository Baseline Audit and Full Improvement Backlog

## Purpose, triggers and limits

**On the first authorized Orchestrator adoption/start in a target repository, perform a comprehensive, evidence-scoped baseline audit BEFORE the first Worker feature dispatch.** Record ALL confirmed, distinct, actionable improvement findings as GitHub Issues in the first backlog-creation pass, not only the next milestone's READY items. Creating all backlog Issues is **not** permission to run them all. New repos with only a scaffold must be audited as scaffolds; never fabricate product source or failures. Existing repos/forks must retain current code, history, licenses, rules, CI and open work; follow `docs/EXISTING-REPOSITORY.md`.

A full baseline is complete only to the extent tools actually permit inspection; mark PARTIAL and list inaccessible directories/private dependencies or skipped checks. This policy does **not** create an automated scanner, GitHub write permission, native subagent runtime, scheduler, secrets access or guaranteed coverage.

On resuming an existing project, read existing baseline/Issues/PRs and assess actual changed files, incident reports, policy changes and milestone outcomes. Conduct a scoped **incremental audit** if warranted; do not repeat a full audit or recreate old issues unless significant new evidence demands it. Re-baseline after major architectural changes, repository migration or owner request.

## Preflight and evidence inventory (read-only first)

1. Verify the exact target `owner/repo`, repository access/visibility, default branch, **audited commit SHA**, time, current Issues/PRs (including closed/merged), existing audits and human approvals. The source template and the project repo have separate task backlogs.
2. Identify whether this is (a) template-only new repo; (b) existing application; (c) fork; or (d) private independent upstream copy. Do not use `Use this template` to overwrite an existing repository. Check `LICENSE`, `NOTICE`, `CONTRIBUTING.md`, `AGENTS.md`, product specs, roadmap, upstream remote and existing ownership rules.
3. Map source tree, entry points, dependency manifests, interfaces/data models, quality and regression tests, CI workflow configuration, deploy/release/rollback policy, access boundaries and known reliability/debt. Review security/privacy handling **without reading, publishing or copying secrets**, and note quota/permission limitations. Test execution is separate and only performed when authorized; `NOT RUN` and `UNKNOWN` cannot become `PASS`.
4. Cross-reference existing bug reports, architecture decisions, in-flight branches/PRs, prior audits and related feature commitments. Distinguish present verified observations from speculative improvements. Note inspection blind spots and affected baseline SHA so findings are not falsely timeless.

## Findings: classification and triage

Record for each candidate: title, **CONFIRMED** or **UNVERIFIED**, reference to observed file/line/PR/check/source SHA (or clear missing evidence), impact, severity `P0` critical / `P1` high / `P2` normal / `P3` nice-to-have, risk class, reproduction/observation, intended outcome, allowable/forbidden paths, acceptance/evidence, dependencies, overlapping ownership, owner decisions and links to existing Issues.

- **CONFIRMED actionable**: either create a new `TRIAGED` Issue for one independently verifiable outcome, or link/update the pre-existing matching Issue. Group items only when they cannot be accepted separately; split independent fixes. Include migration/CI/security risks without inventing pass/fail evidence.
- **UNVERIFIED**: never state that a defect has been proved. When investigation is actionable, create a `PROPOSED` investigation Issue with a bounded verification objective; otherwise report as a question/gap, not a bogus implementation ticket.
- **Already covered**: update/link the original Issue or active PR rather than duplicating it. Check both open and closed history before creating a replacement; if reopening is required, explain why and preserve links.
- **Speculative feature ideas/product choices**: collect as clearly labeled proposals and do not turn them into approved requirements. If owner-approved vision is absent, product change Issues remain PROPOSED/awaiting decision; read-only/governance issues may be TRIAGED as appropriate.

## One-time full backlog publication

When authorized GitHub Issue writes are available, **publish all distinct confirmed actionable findings found in this baseline audit before choosing the first READY dispatch batch**. Use `.github/ISSUE_TEMPLATE/ai-task.yml` or matching canonical GitHub Issue bodies:

```text
Protocol: Agent-Coordination/v1
Agent-ID: UNASSIGNED
Execution-Mode: QUEUED
Launcher: none
Activation-State: NOT_STARTED
Run-Reference: none
Vision-Revision: <actual approved ID or DRAFT-NOT-APPROVED>
Instruction-Revision: 1
Task-State: TRIAGED
Branch: pending
Base-SHA: pending
Priority: P1
Audit-Source-SHA: <40-character audited commit SHA>
Audit-Evidence: <actual file/line, review reference or recorded observation>
Allowed-Paths: <expected future scope, refine at READY>
Forbidden-Paths: <explicit exclusions>
Depends-On: <issue references or none>
Objective: <one measurable improvement>
Acceptance: <observable result / evidence required>
Reviewer: pending
Risk: medium
```

An investigation uses `Task-State: PROPOSED` and `Objective: determine whether ...` with an acceptance criterion specifying evidence needed; do not call it a confirmed bug. `TRIAGED` is **not READY**. Issue numbers can only be known after creation; update dependencies with real numbers and then refresh Issue references. On API rate/permission limits, stop honestly and disclose **created, linked, skipped/NOT POSTED counts**; never claim a complete backlog with partial writes. Do not treat a generated prompt or local markdown as a posted Issue.

Report the count of confirmed findings, new vs existing linked Issues, investigations, gaps, P0/P1 ordering, dependency chains, and which subset can actually be promoted to READY now. Do not create branches/assign Workers for all backlog items. For promotion, verify approved vision, independent work scope/acceptance, resolved dependencies, real Agent/reviewer and current task Base-SHA, set `Execution-Mode` and branch, then `Task-State: READY` under `docs/COORDINATION.md`.

## Baseline report and future refresh

For the **target** project, adapt `templates/AUDIT-BASELINE.md` as a concise `docs/AUDIT-BASELINE.md` (or an agreed namespaced location for existing repos). Commit this snapshot only via a scoped integration PR; if writes are unavailable deliver an **uncommitted/NOT POSTED** proposal instead. Record inspected SHA/date, scope and limitations, confirmed/unknown issue links and acceptance decision. **Do not duplicate the living task tracker** in the baseline document; GitHub Issues remain canonical.

On every later Orchestrator start, refresh actual GitHub Issues/PRs/recent changes, update the affected baseline findings and incrementally create only genuinely new, deduplicated Issues. On materially changed source or scope, invalidate stale evidence instead of blindly trusting the old snapshot.

## Safety and owner authority

Audit is authorized to *inspect* only available non-secret material. Issue publishing and repository writes require actual connected rights and owner's allowed scope; no mandate to write outside authorization. Unapproved product vision stops broad feature implementation. Keep no-secrets, one-task-one-branch-one-PR, reviewer independence and `docs/MERGE-AUTHORITY.md` intact. For this template source repository, GitHub Actions quota and Branch Protection remain deferred; never use this audit protocol to trigger tests or change protections. This documentation does not assert an audit has already been performed on any future project.
