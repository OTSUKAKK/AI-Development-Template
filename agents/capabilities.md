# Agent Capability Registry

The Orchestrator uses this **optional, expandable** registry to route work. There is no minimum or maximum number of agents in this template. Every entry describes an available operator or approved automation identity; it does not grant permissions.

| Agent ID | Operator / runtime | Available tools and GitHub rights | Verified strengths | Quota / availability | Recent evidence | Last checked |
| --- | --- | --- | --- | --- | --- | --- |
| [orchestrator] | [human or AI runtime] | [confirmed access] | [measured] | [budget] | [PR or Issue URL] | [date] |
| [worker-id] | [human-operated account or runtime] | [confirmed access] | [measured] | [budget] | [PR or Issue URL] | [date] |

Add or remove rows as actual access changes. Do not assume model subscription tier, account, nickname or role proves coding ability. Assignments must be backed by a scoped GitHub Issue and independently reviewable evidence.

## Routing policy

Consider dependency order, severity, independent review availability, code ownership overlap, operator availability, cost ceilings and prior observed reliability.

Do not store passwords, session tokens, personal account credentials or private prompts here.
