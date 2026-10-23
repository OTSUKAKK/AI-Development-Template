# Agent Capability Registry

The Orchestrator uses this **expandable, mandatory-to-verify-before-dispatch** registry to route work. There is no minimum or maximum number of agents in this template. Every entry describes an available operator or approved automation identity; it does not grant permissions.

| Agent ID | Operator / runtime | Available tools and GitHub rights | Verified strengths | Quota / availability | Recent evidence | Last checked |
| --- | --- | --- | --- | --- | --- | --- |
| [orchestrator] | [human or AI runtime] | [confirmed access] | [measured] | [budget] | [PR or Issue URL] | [date] |
| [worker-id] | [human-operated account or runtime] | [confirmed access] | [measured] | [budget] | [PR or Issue URL] | [date] |

Add or remove rows as actual access changes. Do not assume model subscription tier, account, nickname or role proves coding ability. Assignments must be backed by a scoped GitHub Issue and independently reviewable evidence.

## Initial provisioning and active-worker sizing

Before allocating a new project's first tasks, the Orchestrator derives a **recommended active Worker count** from the **next milestone's actually independent READY work**, shared interface ownership, review capacity, tool access and expected account quotas. The recommended count is not the total number of roadmap features and need not equal the number of conversations the owner can open.

Confirm with the owner how many separate chats/operators can **actually** be launched and what tools and permissions each has, but **only ask if unrecorded or changed**. A Plus account with several chat threads has a shared account usage budget; those threads are not independent paid quotas. An Agent-ID identifies a logical role/session, not a verified person, unique GitHub login or autonomous runtime.

Record per Agent-ID whether `AVAILABLE`, `ASSIGNED`, `AWAITING_LAUNCH` or `UNAVAILABLE`, the latest assigned Issue URL, and a date/real check reference when known. Do not invent concurrent availability. The Orchestrator may use fewer agents than the owner offers. No minimum of 3 Workers is required; specialize only provisionally and rebalance after evidence from completed Issues. Preserve an independent reviewer for substantive PRs.

## Routing policy

Consider dependency order, severity, independent review availability, code ownership overlap, operator availability, cost ceilings and prior observed reliability.

Do not store passwords, session tokens, personal account credentials or private prompts here.
