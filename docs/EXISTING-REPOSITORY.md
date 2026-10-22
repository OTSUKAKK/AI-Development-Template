# Existing Repository Onboarding: Fork / Private Upstream

Use this guide when adding the engineering workflow to a repository that already has application code. **Do not replace the application with the starter template.** Adopt only the missing governance files, and review all collisions first.

## Supported modes

| Mode | Source | Recommended workflow |
| --- | --- | --- |
| New project | Newly created repo | Use GitHub Template; complete product specs |
| Public fork | GitHub fork of public upstream | Keep GitHub fork relationship; preserve upstream license and history |
| Private upstream copy | Independent private repository cloned from upstream | Track original using local Git `upstream` remote; do not claim GitHub has a fork relationship |
| Existing owned project | Codebase already under development | Integrate only required agent/issue/handoff files via scoped PR |

**GitHub visibility:** a GitHub fork of a public repository normally remains public. If work must be private, create an independent private repository from a permitted clone and track the source explicitly.

## Intake checklist: before proposing code

1. Record original repository URL, source branch, base commit SHA and whether the project is a GitHub fork or independent copy.
2. Inspect `LICENSE`, `NOTICE`, `CONTRIBUTING.md`, existing `AGENTS.md`, developer docs and upstream policies. Public code is not automatically licensed for unrestricted modification or reuse.
3. Inspect CI workflows, package manifests, existing test commands, secrets usage and deployment policies.
4. Run baseline checks where execution is authorized; mark any unavailable checks `NOT RUN`. Record pre-existing failing tests.
5. Prepare a *file-by-file merge proposal*, especially for `AGENTS.md`, `.github/workflows/*`, Issue templates and PR templates. Never overwrite existing governance or CI without reviewing its behavior.
6. Prefer `ai-workflow/` or another agreed namespace where folder naming collisions exist. Preserve upstream files when possible.
7. Apply the additions on an independent branch, request a PR review, and capture approval before merging.
8. Distinguish local product modifications from upstream code and document intentional divergence.

## Private upstream copy: local Git example

Only run these commands in the **correct local checkout** after verifying existing remotes. Replace placeholders and do not repeat `remote add` when `upstream` is already present.

```bash
git remote -v
git remote add upstream https://github.com/ORIGINAL/REPOSITORY.git
git fetch upstream
git branch -r
```

The upstream default branch may be `main`, `master` or another name. Fetching updates does not merge them automatically. To synchronize, open a review branch, inspect the diff/changelog/license, merge or rebase deliberately, run actual project tests, and review the result in a PR. Do not force-push shared branches or automatically overwrite local changes.

## Suggested project-local tracking

Document the following in project-local files (or existing project documentation):

- `ai-workflow/UPSTREAM.md`: source URL, GitHub fork vs independent copy, branch, base SHA, source license and contact/links.
- `ai-workflow/BASELINE.md`: original build/test results, known failures, architecture and dependencies.
- `ai-workflow/LOCAL-CHANGES.md`: intentional differences, owner decisions, compatibility constraints.
- `ai-workflow/SYNC-POLICY.md`: when to check for upstream updates, review/CI requirements, conflict rules and authorized merge owners.

These files are optional for a new project and strongly recommended for a maintained fork/private upstream copy. Keep records free from credentials or private personal data.

## Acceptance for onboarding

Onboarding is complete only if the original application files/history remain intact, adopted documents reflect the project's actual tooling, original CI is not silently disabled, license obligations are preserved, and the project owner accepts the integration PR.

A template-only CI success **does not validate upstream compatibility, application functionality or deployment readiness**.
