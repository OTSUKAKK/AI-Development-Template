# Self-hosted CI and workspace lifecycle

For owner-approved private repositories, use repository-scoped, labeled self-hosted runners. Preserve OS-specific tests on a compatible runner; do not silently drop them or migrate public repositories to a trusted private network. Confirm registration, labels, OS/toolchain, disk capacity and runner availability before changing a workflow. A personal-account repository runner is not automatically available to other repositories.

Use a distinct least-privilege service account and disposable checkout workspace for each new repository. Do not grant broad administrator privileges, Docker socket access, router keys, Cloudflare tokens or other management credentials to general CI. Build jobs requiring privileged containers or signing need a separately approved isolated environment. Preinstall dependencies under administrative control; do not assume hosted Ubuntu packages exist on Debian. Use pinned language versions and job-local virtual environments (e.g. managed Python 3.12 via uv on Runner2).

## Cleanup contract

1. Complete tests and package builds; upload declared artifacts or publish authorized releases before cleanup.
2. Add a final workflow cleanup step using `if: always()` for job-created temporary environments and build outputs. Restrict deletion to known job-owned paths; do not delete shared source, caches, SDKs or other jobs' files.
3. Configure a host-managed `ACTIONS_RUNNER_HOOK_JOB_COMPLETED` script outside the runner application directory for residual disposable workspace cleanup. Validate exact repository/workspace identity, reject mounted or escaping paths, run as the runner account, and apply a timeout. Keep the runner installation, diagnostic logs, package/download caches and toolchains outside the disposable workspace.
4. Cancellation or power loss can prevent cleanup: reconcile abandoned job directories only after confirming the jobs have ended and unique data/artifacts are preserved.
5. Verify a real CI job, artifact availability and the Complete runner log. Keep results marked NOT VERIFIED until actual evidence exists. Revert the workflow and disable its hook if cleanup breaks a required action.

Prefer one active job per runner. Monitor aggregate host capacity and keep unrelated tenants isolated. Preserve the existing issue, task-branch, review and merge authority rules.

Reference: https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/run-scripts
