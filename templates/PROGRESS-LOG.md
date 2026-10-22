# Agent Progress Comment — Paste Into Assigned GitHub Issue

> Comments, not extra Git commits, are the default progress log. Fill only observed facts; mark unavailable results rather than guessing.

```text
Protocol: Agent-Coordination/v1
Agent-ID: <registered ID>
Issue: #<number>
Instruction-Revision: <revision actually read>
Update-Type: ACK | PROGRESS | BLOCKED | READY_FOR_REVIEW | HANDOFF
Task-State: READY | IN_PROGRESS | BLOCKED | IN_REVIEW
Branch: <task branch>
Head-SHA: <actual SHA or UNKNOWN>
Completed-Since-Last-Update:
- <specific result>
Verification:
- <PASS / FAIL / NOT RUN; command, URL or evidence>
Blocker:
- <none or exact problem>
Next-Action:
- <what happens next and who owns it>
Coordinator-Decision-Needed: YES | NO
```

An ACK only confirms the current instruction revision was read; it does not imply completion. Re-read and re-ACK a changed revision before continuing. If the GitHub comment was not really posted, mark `NOT POSTED` in the chat handoff.
