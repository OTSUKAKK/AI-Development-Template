# CI runner selection and workspace lifecycle

Choose the runner according to measured CI demand, operating system, security and maintenance cost; private repository status alone is not a reason to use self-hosted CI.

## Runner selection

- Prefer GitHub-hosted runners for infrequent, lightweight validation, documentation, and small builds within the available Actions allowance. Hosted jobs already receive a fresh execution environment; no persistent local runner or host cleanup hook is required.
- Use repository-scoped, labeled self-hosted runners for frequent, resource-intensive builds/tests or workloads that need a specific local toolchain. Review actual job frequency, runtime, disk, and quota before migrating. Confirm registration, labels, OS compatibility, available capacity, and security before changing a workflow.
- Preserve OS-specific tests on compatible runners. Do not silently drop tests or run untrusted public pull requests on a trusted private-network host. Keep sensitive signing and privileged container builds in separately approved isolated environments.
- Where self-hosted CI is justified, use a least-privilege service account and disposable checkout. Do not grant broad administrator privileges or access to router keys, Cloudflare tokens, or unrelated management credentials. Preinstall system dependencies administratively and pin required language versions.

## Self-hosted cleanup contract

1. Complete tests and builds; upload declared artifacts or publish authorized releases before cleanup.
2. Use a final `if: always()` step for known job-created environments, build outputs, or sensitive temporary files. Never delete shared source, caches, SDKs, or another job's files.
3. Configure an administrator-managed `ACTIONS_RUNNER_HOOK_JOB_COMPLETED` hook outside the runner application directory for residual disposable workspace cleanup after action post-steps. Validate the exact repository/workspace identity, reject mounted or escaping paths, run as the runner account, and enforce a timeout.
4. Keep the runner installation, reusable toolchains, download caches and diagnostic logs outside disposable workspaces. Reconcile abandoned job directories only after confirming jobs have ended and unique data/artifacts are preserved.
5. Verify actual CI, artifact availability and cleanup logs; record incomplete checks as NOT VERIFIED. If cleanup breaks required actions, revert the workflow and disable the hook.

Prefer one active job per runner and monitor aggregate host capacity. Preserve the existing issue, task-branch, review and merge authority rules. Reassess low-use self-hosted runners periodically; deregister only idle, unused runners after confirming no active workflow depends on them.

Reference: https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/run-scripts
