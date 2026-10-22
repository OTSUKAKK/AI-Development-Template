# Scalable Multi-Agent Engineering Workflow

## Phase 0 — Bootstrap

Owner completes `specs/project.md`. MASTER clarifies requirements, drafts architecture and gets approval for high-impact assumptions.

## Phase 1 — Contract and tasks

MASTER records stable interfaces, splits work into small GitHub Issues using **AI Task**, adds blockers/dependencies and defines independent acceptance evidence. Task Issues are canonical; `memory/STATE.md` is a snapshot only.

## Phase 2 — Dispatch

Assign an authorized agent or human operator per Issue according to demonstrated capabilities and available capacity. Human-operated accounts require direct action by their owners; do not share credentials. Each worker verifies actual access to current files. Parallelize only if code paths and interfaces are non-conflicting. A task may require a separate branch or worktree if the operator's local tooling supports it.

## Phase 3 — Implement

Define acceptance tests, make scoped changes, run commands where tools exist. Chat-only agents supply reviewable code and label tests not run until a human executes them. Record risk and surprises.

## Phase 4 — Review and integrate

Open PR with standardized evidence. CI executes checks; independent reviewer checks requirement coverage, changed paths, vulnerabilities and tests. Failed tasks return to issue owner. Merge only with owner's approval under the repository's actual protection settings. Do not merge for cosmetic green indicators.

## Phase 5 — Record and resume

Issue and PR remain the source of truth. MASTER captures significant ADRs, concise `memory/STATE.md` and handoffs. When any agent starts a new session, refresh from GitHub first. Don't load every historical file if not relevant.

## Bounded recovery

Allow at most two targeted fix attempts per failure by default, then escalate to MASTER. The number is a team policy, not a GitHub-enforced limit. Categorize root cause and keep evidence. Never auto-retry production/destructive operations.

## Version history

Each new repository created from the template is independent. Template changes do not flow automatically into existing projects.
