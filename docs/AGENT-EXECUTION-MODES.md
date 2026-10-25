# Hybrid Agent Execution — Verified native delegates or owner-launched Workers

## Decision authority

This template supports **two dispatch mechanisms**, not a promise that any chat can spawn agents. At every active Orchestrator session: read actual runtime tools, permissions, quota, approved repository rules, ready Issue dependencies and reviewer capacity. A label ("Codex", "Plus", "Subagent") is **not** proof a runnable subagent API is available.

| Execution-Mode | Prerequisite | Who starts Worker | Owner involvement |
| --- | --- | --- | --- |
| `NATIVE_SUBAGENT` | Callable, authorized native delegate / subagent runtime **verified now**, with observable invocation result, scoped work and a way to hand off evidence | Orchestrator via actual exposed runtime | No manual chat launch |
| `EXTERNAL_CHAT` | Owner confirms an accessible independent chat/operator with proper source/GitHub tools | Owner pastes unique Issue-specific startup prompt | Initial wakeup for each newly assigned external task |
| `DIRECT_ORCHESTRATOR` | No useful parallel capacity or a sequential/coordinator-only task, explicitly scoped | Orchestrator | None beyond product/release exceptions |
| `QUEUED` | Not ready, no authorized runner/operator, unmet dependency, or missing review capacity | Nobody until unblocked | Only concrete missing resource or approval |

**Prefer real native delegates where their available tools, trust boundary, reviewer independence, safety and cost make them suitable**. A native subagent can handle code analysis/patches without direct GitHub writes: the Orchestrator must then truthfully integrate the patch on its authorized Issue branch, run actual verification and post a provenance-marked handoff, never impersonate the delegate. Native work still follows one Issue → one fresh branch → one accountable Agent-ID → one PR → independent review. If the runner cannot preserve that contract, choose EXTERNAL_CHAT or DIRECT_ORCHESTRATOR.

## Backlog does not mean activation

Initial audit backlog items have `Task-State: PROPOSED` (unverified) or `TRIAGED` (confirmed, not staffed), and must use `Execution-Mode: QUEUED` with no actual launch or Run-Reference. Before promoting to `READY`, verify owner-approved scope, dependencies, real Agent/reviewer capacity, branch and Base-SHA, and a mode that can really execute. Never run or count `PROPOSED`/`TRIAGED` as active Workers merely because the Orchestrator created all backlog Issues at once. See `docs/REPOSITORY-AUDIT.md`.

## Optional pre-dispatch safety checker

After collecting current Issues and reviewer/worker capacity, `scripts/dispatch_preflight.py` can inspect a locally exported JSON snapshot for candidate scheduling, dependency and path conflicts; see `docs/AUTOMATION.md`. It never reads GitHub live, wakes AI sessions or changes Issues. Verify its inputs against current Issues/PRs and record whether the command really ran. Absence of a Python runtime is not proof of a check; follow the manual verification steps below instead.

## Required capability probe before each dispatch round

1. Inspect **actually exposed** tools/runtime configuration for a subagent/delegate invocation operation, permissions, sandbox/checkout isolation, GitHub read/write access, per-invocation limits, ability to capture returned work, and the cost/quota budget. **Do not try an invented function name or claim a background process exists**. If unknown, mark `NATIVE_UNVERIFIED`; don't dispatch natively.
2. List dependency-ready, non-overlapping Issues and independent reviewers; propose a useful active-Worker count bounded by proven runtime and human capacity.
3. For each Issue record in its **body**: `Agent-ID`, `Execution-Mode`, `Launcher` (`orchestrator-runtime` / `owner` / `orchestrator`), `Activation-State`, `Instruction-Revision`, `Vision-Revision`, branch/base SHA, writable scope, acceptance, dependencies, reviewer and actual evidence link if available. Issue is still authoritative; avoid a competing state queue.
4. **Native mode:** launch using an authorized callable interface with the Issue contract and repo revision. Record invocation/run reference, returned work, logs/errors, known limitations and run/ACK evidence to the Issue via available authorized tools. Mark `RUNNING` only after a real invocation/acknowledgment; `READY` or `AWAITING_RUNTIME_START` does not imply execution. A completed call is not a persistent autonomous service.
5. **External mode:** create the actual Issue, then tell the owner **OWNER ACTION REQUIRED — WAKE AGENT**, with the specific real Issue/PR link, Agent-ID, role and fully filled one-chat launch prompt. Mark `WAITING_FOR_OWNER_WAKEUP` until a genuinely launched Agent posts a current-revision ACK. **Do this for each new task's first delegation** even if the same external session handled a different task before. Do not ask the owner to relay progress; subsequent coordination goes through Issue comments and PRs.
6. If native execution errors or is unavailable, record the cause and safely downgrade to `EXTERNAL_CHAT`, `DIRECT_ORCHESTRATOR`, or `QUEUED`. **Do not silently run two Agents on the same task** or silently change the accountable Agent-ID/Instruction-Revision. Retry only under existing bounded failure rules. Prompt for owner action only if a real external launch is necessary.
7. Before integrating, obtain actual independent review and exact current-SHA CI/verification evidence. Native delegation never bypasses test, device, signing, source authority or owner formal-release approval.

## Evidence and reporting contract

Record `Execution-Mode:`, `Launcher:`, `Activation-State:`, `Run-Reference:` (`none` if none), `Agent-ID:`, `Instruction-Revision:`, observed timestamps when available, and where actual output is posted. Native subagent internal output may be relayed by the Orchestrator *with transparent attribution*; don't claim a GitHub comment was written by a Worker unless it was. If comments cannot be posted, supply exact text marked `NOT POSTED`.

Only notify the owner to **wake external chats** that cannot be invoked from the current authorized runtime. Keep owner approval for formal public releases and other existing owner-reserved actions. A GitHub Issue, prompt, or repo policy is not itself an executing scheduler.
