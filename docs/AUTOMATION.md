# Read-only Dispatch Preflight (optional local helper)

This template remains a governance framework, not an autonomous multi-agent runtime. A text prompt, GitHub login or named AI model does not create subagent invocation permissions. This helper makes the first two levels of automation useful without inventing a scheduler, a live GitHub integration or extra agent accounts.

## Stage 1 — verified manual orchestration (supported)

Read the latest approved specs, Issues, PRs, reviews and current SHA. The Orchestrator confirms actual available workers, verified runner tools, scopes, dependencies and independent reviewer capacity before any dispatch. GitHub Issues are authoritative; handoff files are snapshots.

## Stage 2 — optional local preflight (implemented)

Export a **non-secret, current** JSON snapshot of candidate Issues to a local file. Example:

```json
{
  "worker_capacity": 2,
  "reviewer_capacity": 2,
  "completed_issue_numbers": [20],
  "issues": [
    {
      "number": 21,
      "task_state": "READY",
      "execution_mode": "EXTERNAL_CHAT",
      "priority": "P1",
      "depends_on": [20],
      "allowed_paths": ["src/frontend/"]
    },
    {
      "number": 22,
      "task_state": "READY",
      "execution_mode": "DIRECT_ORCHESTRATOR",
      "priority": "P2",
      "depends_on": [],
      "allowed_paths": ["tests/backend/"]
    }
  ]
}
```

Run:

```bash
python3 scripts/dispatch_preflight.py snapshot.json
python3 -m unittest discover -s tests -v
```

The tool reports selected candidate Issue numbers, conflicts, dependency blocks, missing capacity and external owner wakeups. Its `auto_started` result is always `false`. It does **not** claim GitHub Issues are current, resolve existing PR overlap, verify Worker ACK, make new Issues, create branches, trigger Actions or execute other AI conversations. Its path-overlap detection is conservative, but is not an authorization boundary or semantic interface-conflict detector. Verify current live issues/PRs and use actual CI/review evidence before dispatch or merge.

Use `scripts/validate_issue.py` separately to check the task contract (Issue #9). Neither helper modifies GitHub or consumes GitHub Actions minutes.

## Stage 3 — runtime adapters (not implemented)

Only add a scheduler or native delegate adapter if a real authorized runtime is installed, caller rights and quotas are inspected, run references can be captured, and owner approvals remain enforced. Keep this as a future optional integration: no background orchestration is enabled by this document.

## Current account constraints

The repository owner has deferred GitHub Actions/Branch Protection changes due to the free account quota/plan constraints. This helper cannot repair or replace those protections. Work with explicit local test results and clearly mark Actions as NOT RUN / UNAVAILABLE; no automatic merge is authorized on that basis.
