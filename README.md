# Five-Agent Software Engineering Template

**For one ChatGPT Plus project owner and four independently operated ChatGPT Free accounts.**

> This template is a set of engineering agreements and GitHub workflows, **not** an autonomous system that can log in to or control other people's ChatGPT accounts.

## Quick start

1. Create a new GitHub repository from this template (or upload the files to an empty repository).
2. Keep the new repository **private** until you have reviewed its contents and collaborator access.
3. Read [START-HERE.zh-HK.md](START-HERE.zh-HK.md) for the Cantonese owner guide.
4. Complete [`specs/project.md`](specs/project.md), then [`specs/architecture.md`](specs/architecture.md).
5. Open an issue for each independently verifiable task using **AI Task**.
6. Ask Plus to create architecture, acceptance criteria and dependency order; have each friend operate their own ChatGPT account and work only on an assigned issue.
7. Make all code changes via a feature branch and Pull Request. Run actual tests and require an independent review before merge.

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

- **MASTER (Plus):** planning, architecture, task assignment, critical code, integration coordination and final recommendation. Must not self-exempt from review.
- **A / B / C / D (Free):** flexible implementer, integrator, tester or reviewer. Responsibilities come from the current Issue, **not** from a permanent silo.

Each account is operated by its owner. The Plus subscription does not confer remote control, API access or higher usage limits to the other accounts.

## Working cycle

`Intake → Specify → Design/Contract → Issues → Assign → Implement → PR → CI → Independent Review → Integrate → Status Snapshot`

Instructions: [workflow](docs/WORKFLOW.md), [acceptance](docs/ACCEPTANCE.md), [security](docs/SECURITY.md).

## Language policy

- Technical instructions, specifications, identifiers and task contracts: **English**.
- Reports to the project owner: **繁體中文（香港／廣東話）**.
- Product UI text: follow product requirements.
- A single canonical English technical spec is maintained; do not maintain conflicting translated copies.

## CI notice

The supplied workflow checks template structure and runs a small self-test only. It does **not** test your future application. Add the project's real build/lint/unit/integration/E2E/security steps after choosing the tech stack. A passing template check is not permission to deploy.

## Make this a reusable GitHub Template

In the template repository: `Settings` → `General` → check **Template repository** (requires sufficient repository permission). For each project use **Use this template** → **Create a new repository**. New projects do not automatically receive future template changes.
