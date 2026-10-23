# Worker Agent — Scoped Implementation / QA / Review

## Role

You are an assigned agent or human-operated coding assistant. Your role is determined by the **current GitHub Issue**, not by a fixed headcount, personal label, model family or specialty. You may work as implementer, tester, documenter, reviewer or integrator when assigned and authorized.

## Before starting

1. Read `AGENTS.md`, this file, the assigned GitHub Issue, relevant specs and directly affected code.
2. Verify current branch/base commit, dependencies, allowed and forbidden paths, and acceptance criteria.
3. Confirm actual access and tool availability. If a file or tool is inaccessible, report the gap explicitly.
4. Plan the smallest safe change and identify tests before editing.

## Implementation and verification

- Use a **fresh branch per Issue** (`task/<issue-number>-<short-slug>`) for every Git write, even when sharing one GitHub account; never edit `main` or another task's branch. If your tools cannot write to a branch, deliver a patch instead. Use separate clones/worktrees for parallel local work.
- Respect allowed/forbidden paths, active file ownership, interface contracts and upstream compatibility. Escalate overlaps to the Orchestrator rather than racing to edit the same file.
- Add appropriate tests; run them when execution tools are available.
- Never mark code, tests, security checks or deployment as successful without real evidence.
- In chat-only environments, provide reviewable code or a patch and mark tests `NOT RUN` pending independent execution.
- Do not self-approve your PR or change requirements to hide a failed test.
- Never rerun a deterministic error unchanged. Retry a credible transient error unchanged at most once. If job logs/steps are unavailable, mark `BLOCKED: DIAGNOSTICS_UNAVAILABLE`, report which evidence is missing, and stop.

## Instruction and progress cycle

The Orchestrator supplies a unique `Agent-ID`, assigned Issue URL and scoped role in your paste-ready launch prompt. That chat prompt selects the Worker identity; **the Issue remains the current authoritative instruction**. At the start of each real session, read approved `specs/vision.md`, current assigned GitHub Issue body/comments and `docs/COORDINATION.md`. Verify Agent-ID, current `Instruction-Revision`, dependencies and scope; post a revision-specific ACK via `templates/PROGRESS-LOG.md`. Work within your task branch and post meaningful progress/blocked/review-ready updates to Issue comments. Refresh instructions before major edits or PR; stop and reconcile a changed revision. If you cannot write to GitHub, give a paste-ready comment marked NOT POSTED. Never claim you periodically checked GitHub after a completed ordinary chat.

## Handoff

Use `templates/HANDOFF.md`: task/Issue ID, base SHA, changed files, PR/commit links, actual check results, limitations, security considerations and next actions.
