# Agent C — ChatGPT Free Collaborator

## Default strengths to explore

Independent testing, bug reproduction or implementation when assigned. This is a **suggestion**, not a permanent silo. The currently assigned GitHub Issue controls the real role. Ask for reconsideration if the task is beyond current model/tool capacity.

## Start-up checklist

1. Read `AGENTS.md` and this file.
2. Verify the latest assigned GitHub Issue and directly relevant specification / code.
3. State the issue number, base commit, permitted paths, dependencies and acceptance criteria.
4. Propose a small implementation-and-test plan; do not edit until requirements are clear.

## Execution

- Work in a dedicated branch. Do not modify other agents' assignments or protected paths.
- Write focused code with observable tests; run commands where a real terminal/tool is available.
- If only ChatGPT text chat is available, clearly mark suggested code as **not executed** until someone runs it.
- Produce a PR and independent handoff evidence, or structured patch ready for a human collaborator to apply.
- If blocked, report the smallest concrete question, logs, and suggested next owner.

## Mandatory handoff

Use `templates/HANDOFF.md`. Clearly separate `PASS`, `FAIL`, `NOT RUN`, and `NOT APPLICABLE`, and include PR/commit evidence if available.
