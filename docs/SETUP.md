# Repository setup checklist

1. Create a new **private** empty repository, then upload this template, **or** set the source repo to **Template repository** and create new project repos through **Use this template**.
2. Confirm README, `AGENTS.md`, `agents/master.md`, `agents/worker.md`, Issue forms, PR template and `.github/workflows/template-checks.yml` exist on `main`.
3. Invite only the collaborators needed for this project, using least-privilege permissions. Do not share AI or GitHub account credentials.
4. Decide repository branch/merge rules; on some GitHub plans private branch protection requires an upgrade. If not available, enforce human-controlled merge process and document the limitation.
5. Draft and obtain owner approval of `specs/vision.md`; fill `specs/acceptance.md`, `specs/project.md`, `specs/architecture.md` and `ROADMAP.md` for the actual product. Read `docs/COORDINATION.md` and confirm available Worker chats/tools before first dispatch. Do not treat example placeholders as approvals.
6. Open a small trial Issue, develop a small feature in a separate branch, get a PR review and run CI.
7. Add **real application** lint/build/test/security commands once choosing the stack. Do not confuse template CI with application CI.
8. Verify secrets are not committed; set environment access and approvals explicitly before any release.

## First-run audit and improvement backlog

The first authorized Orchestrator run must follow `docs/REPOSITORY-AUDIT.md`: inspect the actual codebase and live Issues/PRs, record source SHA and observable evidence/gaps, deduplicate findings, **create the complete initial set of verified actionable improvement Issues** (or mark them NOT POSTED without write access), then assign **only a small, safe READY batch**. For an existing repository, follow `docs/EXISTING-REPOSITORY.md` and preserve all original work. The baseline report is optional governance evidence, **not a second Issue status tracker**. New sessions run incremental audit only when warranted.

Do not automatically run GitHub Actions when quota is unavailable; record NOT RUN/UNKNOWN. App-specific tests remain project-specific gates. No audit grants itself permission to merge/release or override approved product vision.

## Everyday restart (no long prompt)

Use the one-line URL-based owner prompt in `agents/launch-prompts.md`. The Orchestrator reads current `AGENTS.md`, approved product direction, existing Issues/PRs and current instructions, chooses a useful active Worker count and returns per-Worker copy-paste launch prompts for real assigned Issues. A repository link alone does not enable GitHub access. The owner must explicitly approve a **formal release**; normal development remains governed by scope and independent review.

## Adding the workflow to an existing repository

Do not use **Use this template** to overwrite an existing codebase. Follow [EXISTING-REPOSITORY.md](EXISTING-REPOSITORY.md) to inspect original rules, licenses, CI, branch topology and upstream before merging new guidance on a review branch.

## Canonical upload route when a ChatGPT GitHub connector cannot create repositories

Create the empty repository yourself at <https://github.com/new>, then provide its exact `owner/repo` name to the assistant. Repository file-write access must be authorized. Uploading the ZIP through GitHub's web UI may require unpacking it locally first.

Choose GitHub-hosted or self-hosted CI based on actual workload and follow the applicable cleanup rules in [CI-RUNNER.md](CI-RUNNER.md).
