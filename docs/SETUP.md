# Repository setup checklist

1. Create a new **private** empty repository, then upload this template, **or** set the source repo to **Template repository** and create new project repos through **Use this template**.
2. Confirm README, `AGENTS.md`, `agents/master.md`, `agents/worker.md`, Issue forms, PR template and `.github/workflows/template-checks.yml` exist on `main`.
3. Invite only the collaborators needed for this project, using least-privilege permissions. Do not share AI or GitHub account credentials.
4. Decide repository branch/merge rules; on some GitHub plans private branch protection requires an upgrade. If not available, enforce human-controlled merge process and document the limitation.
5. Create actual project specs; remove example-only placeholders only in project-specific specs, not in reusable templates.
6. Open a small trial Issue, develop a small feature in a separate branch, get a PR review and run CI.
7. Add **real application** lint/build/test/security commands once choosing the stack. Do not confuse template CI with application CI.
8. Verify secrets are not committed; set environment access and approvals explicitly before any release.

## Adding the workflow to an existing repository

Do not use **Use this template** to overwrite an existing codebase. Follow [EXISTING-REPOSITORY.md](EXISTING-REPOSITORY.md) to inspect original rules, licenses, CI, branch topology and upstream before merging new guidance on a review branch.

## Canonical upload route when a ChatGPT GitHub connector cannot create repositories

Create the empty repository yourself at <https://github.com/new>, then provide its exact `owner/repo` name to the assistant. Repository file-write access must be authorized. Uploading the ZIP through GitHub's web UI may require unpacking it locally first.
