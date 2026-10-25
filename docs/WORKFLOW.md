# Scalable Multi-Agent Engineering Workflow

## Phase 0 — Bootstrap

Owner describes the desired finished product once. MASTER drafts `specs/vision.md` and seeks explicit approval, then defines `specs/acceptance.md`, `specs/project.md`, architecture and outcome-based `ROADMAP.md` before broad parallel development.

## Phase 0.5 — Initial repository audit and complete improvement backlog (required)

Before first feature dispatch, use `docs/REPOSITORY-AUDIT.md` to inspect the **actual target repo** and live GitHub state. For existing codebases, first protect source/history and assess existing rules without overwriting them. For new empty/template repos, examine setup and governance plus whatever application exists; do not fabricate findings. Write an evidence-scoped baseline tied to the audited commit SHA and time. Deduplicate against pre-existing open/closed Issues and PRs. Create one Issue for every **distinct confirmed actionable improvement** in the initial pass (or report NOT POSTED if write authorization is missing), with impact, source evidence, dependencies and acceptance; hypotheses are `PROPOSED` investigation work. Do **not** mistake complete initial backlog registration for permission to start every task. Retain a historical audit snapshot but keep Issues as the authoritative active backlog.

On later starts, inspect the previous audit and current repo state and perform a **delta/trigger-based audit** where changes justify it rather than a full repeat. If owner product direction is unapproved, auditing and non-destructive governance planning may proceed, but broad feature work and unapproved scope changes must wait for owner approval.

## Phase 1 — Contract and tasks

MASTER records stable interfaces, splits work into small GitHub Issues using **AI Task**, adds blockers/dependencies and defines independent acceptance evidence. Task Issues are canonical; `memory/STATE.md` is a snapshot only.

## Required workflow invariant

**One Task → One Branch → One Accountable Agent → One Pull Request → Independent Review.**

A GitHub account identifies an operator, while a task branch isolates proposed changes. Different accounts still require branches; one account can operate several task branches. Create an Issue first, then a fresh branch `task/<issue-number>-<short-slug>` from the recorded base SHA. Record one accountable operator, scoped paths, dependencies, reviewer and acceptance criteria in the Issue. Never use permanent agent branches or write to `main` directly.

## Phase 1.5 — Size the active team and select execution modes

After the owner approves the product direction and the next ready milestone is understood, MASTER recommends how many **active** Workers are useful now, based on dependency-ready work, shared paths/interfaces, reviewer capacity and cost/quota. First verify whether an **actually callable, authorized native subagent runner** exists; then inspect registered external chats/operators in `agents/capabilities.md` (ask owner about missing external capacity only if needed). Choose `NATIVE_SUBAGENT`, `EXTERNAL_CHAT`, `DIRECT_ORCHESTRATOR` or `QUEUED` per task under `docs/AGENT-EXECUTION-MODES.md`. Publish a real Issue for each task. Launch native subagents only via real tools with invocation evidence; produce individualized copy-ready prompts and owner wakeup alerts **only for EXTERNAL_CHAT**. Require real ACK/evidence for activation. Re-evaluate staffing each later round instead of permanently fixing A/B/C specialties or repeatedly asking about unchanged availability.


## Phase 2 — Dispatch

Assign **one accountable agent/operator per Issue** based on capability, permission and capacity. Human-operated accounts require direct operator action. Before parallel dispatch, compare the allowed write paths of all active Issues and PRs; check shared interface contracts too. If paths overlap, explicitly split ownership, sequence the work, or assign one integrator. Do not race to write a shared file. A worker without permission to create a task branch hands off a patch instead. Use separate worktrees/clones for simultaneous local editing.

## Phase 3 — Implement

On the designated task branch, confirm base SHA and allowed/forbidden paths, define tests, implement the smallest scoped change and run available checks. Never edit `main` or another task's branch. For scope expansions, obtain Orchestrator approval and update the Issue first. Chat-only agents supply reviewable patches and label tests NOT RUN. When Actions are unavailable, record the exact verification status (PASS / FAIL / NOT RUN / UNKNOWN / N/A) without claiming CI passed. Record actual evidence and changed files.

## Manual safeguards for repos without active Actions/branch protection

Follow `docs/MERGE-AUTHORITY.md` before each merge. Use Issue → fresh task branch → PR for **every AI repository change**, never push directly to unprotected `main`. Mark unexecuted Actions/tests `NOT RUN` and unavailable checks `UNKNOWN`, not PASS. Require the owner's explicit approval for important/high-risk changes, and separately for a narrow template/doc exception where checks or independent review are missing. Do not use an exception intended for template maintenance to waive real application-code verification.

## Merge permissions and approval

`docs/MERGE-AUTHORITY.md` is the canonical decision table. GitHub write permission alone does not grant merge authority. Require a documented standing owner delegation for routine low-risk integration, otherwise obtain owner per-PR approval; high-risk merges and all formal releases have separate owner approval. The current GitHub Free quota and branch-protection limitations are deferred, not repaired, and cannot be silently treated as passing checks.

## Phase 4 — Review and integrate

Open **one PR per Issue** with responsible agent, branch/base SHA, changed-path list, tests and intended independent reviewer. The reviewer checks acceptance, security, interface compatibility and overlaps with still-open PRs; mergeability alone does not prove logical compatibility. Rebase/update and retest affected changes after other tasks merge. A failed or inconclusive required check blocks VERIFIED status and normal merge. See the narrow, explicitly owner-approved documentation/non-production-template exception in `docs/MERGE-AUTHORITY.md`; an exceptional merge must retain NOT VERIFIED status for the waived gate and can never be described as CI PASS. Follow `docs/MERGE-AUTHORITY.md`: ordinary low-risk merge only with recorded standing delegation (otherwise owner per-PR approval); high-risk merge always requires owner approval. Never treat a waived or unavailable CI gate as PASS.

## Phase 5 — Record and resume

Issue and PR remain the source of truth. MASTER captures significant ADRs, concise `memory/STATE.md` and handoffs. When any agent starts a new session, refresh from GitHub first. Don't load every historical file if not relevant.

## Bounded recovery

Classify the failure and capture command, job URL, error, attempt and commit SHA. A documented transient network/service fault may be rerun **once unchanged**; on a repeated failure, stop. A deterministic code, test or integration failure needs a justified fix or new diagnostic evidence before another run. When GitHub Actions job steps/logs cannot be retrieved, report `BLOCKED: DIAGNOSTICS_UNAVAILABLE`, request the specific missing UI message, and do not retry blindly. Permission/billing, security and destructive-operation failures require owner escalation. Required checks failing or unknown: **NOT VERIFIED — DO NOT MERGE under normal authority**. Any documented owner-approved exception must meet the narrow scope and evidence requirements of `docs/MERGE-AUTHORITY.md`.

## Asynchronous coordinator/worker updates

Use `docs/COORDINATION.md`: the GitHub Issue body contains versioned instructions with Agent-ID, Vision-Revision and Instruction-Revision; Issue comments hold Worker ACKs, progress and blockers. When invoked, the Orchestrator reads new comments, checks PR evidence and publishes the next small batch. Workers read/acknowledge the latest revision on session start and log meaningful milestones. Ordinary completed ChatGPT conversations do not wake up by themselves; scheduling needs a real authorized scheduler/runtime.

## Version history

Each new repository created from the template is independent. Template changes do not flow automatically into existing projects.
