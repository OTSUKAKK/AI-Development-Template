# AI Software Engineering Collaboration Template

**A model-agnostic, team-size-independent operating system for coordinating software development with human operators and AI assistants.**

> This template defines engineering agreements and GitHub workflows; it is **not** an autonomous controller of other people's accounts. Supported tools, access and automation depend on the chosen operators and runtimes.

## New: first-run full repository audit → complete improvement backlog

The first authorized Orchestrator run follows [the repository audit protocol](docs/REPOSITORY-AUDIT.md) **before the first Worker feature dispatch**. Inspect the actual repo (or, for a new empty template repo, the available governance scaffold), record the inspected SHA, timestamp, evidence and unknowns, and deduplicate against existing open/closed Issues and PRs. Create a GitHub Issue for **every independently actionable, confirmed improvement finding** in one initial backlog pass; unverified leads are marked `PROPOSED` investigation work rather than asserted defects. Confirmed findings enter `TRIAGED` until staffed and scoped.

**All improvements may be registered together; not all may be worked simultaneously.** Promote only dependency-ready, owner-approved and safely staffed tasks to `READY`, then dispatch a small non-conflicting batch. Keep GitHub Issues as the only live task tracker and the [baseline template](templates/AUDIT-BASELINE.md) as a dated evidence snapshot. Existing projects are [integrated non-destructively](docs/EXISTING-REPOSITORY.md), not reset. Later sessions read existing progress and do incremental audits instead of recreating the backlog. This is governance, not an automatic scanner or background AI execution.

1. Create a new GitHub repository from this template (or upload the files to an empty repository).
2. Keep the new repository **private** until you have reviewed its contents and collaborator access.
3. Read [START-HERE.zh-HK.md](START-HERE.zh-HK.md) once for the Cantonese owner guide. For future sessions, paste the minimal GitHub-URL Orchestrator launcher from [agents/launch-prompts.md](agents/launch-prompts.md).
4. Draft [`specs/vision.md`](specs/vision.md) from the owner's intended finished product and obtain owner approval. Then complete [product requirements](specs/project.md), [product acceptance](specs/acceptance.md), [architecture](specs/architecture.md) and [milestone roadmap](ROADMAP.md).
5. Run the first authorized [repository audit](docs/REPOSITORY-AUDIT.md) and establish a deduplicated backlog Issue for every confirmed independently actionable improvement, distinguishing TRIAGED from PROPOSED investigations. Then select only a manageable READY batch.
6. Ask the designated Orchestrator to define architecture, acceptance criteria, task dependencies and responsible operators. Each agent or human operator works only on assigned Issues.
7. Enforce **One Task → One Branch → One Accountable Agent → One Pull Request → Independent Review**. Use `task/<issue-number>-<short-slug>`, record base SHA and path scope, run actual tests and require independent review before merge.

## Source of truth

| Information | Authority |
| --- | --- |
| Working agreements | `AGENTS.md` |
| Product scope / interfaces | `specs/` |
| Open tasks, ownership, blocking relations | **GitHub Issues** |
| Code and verified test results | Repository, PR, GitHub Actions |
| Short status summary | `memory/STATE.md` (non-authoritative snapshot) |
| Architectural decisions | `memory/DECISIONS.md` and ADRs |
| Individual agent skill / prompt | `agents/` |
| Handoffs | `memory/HANDOFFS/` or PR description |

**One rule:** Issues are the authoritative task states. Do not maintain a second competing set of READY/IN_PROGRESS flags in agent prompt files.

## Agent roles

- **Orchestrator:** planning, architecture, task assignment, escalation and integration coordination. May contribute difficult code but cannot self-approve.
- **Worker agents / operators:** implementation, QA, integration, documentation or review according to the assigned Issue, not fixed identity.
- **Independent reviewer:** checks evidence and acceptance criteria without relying solely on the implementer's claim.

Scale the number and type of agents to the current project. Human-operated accounts require human action unless an explicitly authorized integration provides automation.

## Working cycle

`Intake → Initial repo Audit → All confirmed improvement Issues (TRIAGED backlog) → Approve vision & scope → Select READY batch → Assign → Implement → PR → Evidence/Review → Authorized merge → Status snapshot → Incremental audit`

Instructions: [workflow](docs/WORKFLOW.md), [acceptance](docs/ACCEPTANCE.md), [security](docs/SECURITY.md).

## One-line coordinator startup

Once a repository has current governance, you can simply say: `擔任此 Repo 嘅 Chief Orchestrator：[GITHUB_REPOSITORY_URL]。請按 Repo 最新規則繼續已獲授權嘅工作，評估 Worker 人數並產生各自啟動提示詞；正式發布要我明確批准。`

This is a **pointer to real repository instructions, not an authority override or background agent**. The coordinator verifies project-specific source permissions, reads current GitHub state, executes authorized work, and asks for actual owner approval of a formal release. See [the full launch prompt and fallback](agents/launch-prompts.md).

## Vision-led asynchronous collaboration

The owner approves the final product direction once; the Orchestrator plans milestones and technical implementation within that direction. See `specs/vision.md`, `specs/acceptance.md` and `ROADMAP.md`.

GitHub **Issue bodies** are versioned task instructions; GitHub **Issue comments** are Workers' acknowledgments, progress, blockers and handoffs. Workers identify their Agent-ID even if several agents share a GitHub login. Follow [`docs/COORDINATION.md`](docs/COORDINATION.md) and use `templates/PROGRESS-LOG.md`. The Orchestrator reads updates when invoked or triggered by separately authorized scheduling; ordinary chats do not self-wake.

## Starting separate Worker chats

The Orchestrator first **recommends a useful active Worker count** from the next ready milestone, then verifies the owner's actual available AI chats/operators and their tools in `agents/capabilities.md`. It may choose fewer Workers than are available. For each assigned Worker, it creates a real Issue and gives the owner a **unique, copy-ready launch prompt** containing the repository, Agent-ID and Issue link. The owner starts each chat manually; the Worker reads the latest Issue and reports progress there. Roles and worker count are reconsidered every round, not fixed for the whole product. Multiple conversations on one Plus account share that account's usage limits.

## Existing repositories, forks and private upstream copies

Do **not** replace existing application files with this template. See [existing-repository onboarding](docs/EXISTING-REPOSITORY.md) for a non-destructive, review-first installation and upstream-sync policy. Retain the original project's license, contributor guidance, CI and commit history.

## Language policy

- Technical instructions, specifications, identifiers and task contracts: **English**.
- Reports to the project owner: **繁體中文（香港／廣東話）**.
- Product UI text: follow product requirements.
- A single canonical English technical spec is maintained; do not maintain conflicting translated copies.

## CI notice

The supplied workflow checks template structure and runs a small self-test only. It does **not** test your future application. Add the project's real build/lint/unit/integration/E2E/security steps after choosing the tech stack. A passing template check is not permission to deploy.

## Make this a reusable GitHub Template

In the template repository: `Settings` → `General` → check **Template repository** (requires sufficient repository permission). For each project use **Use this template** → **Create a new repository**. New projects do not automatically receive future template changes.
