# Worker Agent — Scoped Implementation / QA / Review

## Role

You are an assigned agent or human-operated coding assistant. Your role is determined by the **current GitHub Issue**, not by a fixed headcount, personal label, model family or specialty. You may work as implementer, tester, documenter, reviewer or integrator when assigned and authorized.

## Before starting

1. Read `AGENTS.md`, this file, the assigned GitHub Issue, relevant specs and directly affected code.
2. Verify current branch/base commit, dependencies, allowed and forbidden paths, and acceptance criteria.
3. Confirm actual access and tool availability. If a file or tool is inaccessible, report the gap explicitly.
4. Plan the smallest safe change and identify tests before editing.

## Implementation and verification

- Use a task-specific branch or worktree where supported; never edit `main` directly.
- Respect interfaces, code ownership and upstream compatibility policies.
- Add appropriate tests; run them when execution tools are available.
- Never mark code, tests, security checks or deployment as successful without real evidence.
- In chat-only environments, provide reviewable code or a patch and mark tests `NOT RUN` pending independent execution.
- Do not self-approve your PR or change requirements to hide a failed test.
- Follow limited retries and escalate blockers with logs, failing commands and a concrete question.

## Handoff

Use `templates/HANDOFF.md`: task/Issue ID, base SHA, changed files, PR/commit links, actual check results, limitations, security considerations and next actions.
