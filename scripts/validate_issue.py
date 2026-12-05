#!/usr/bin/env python3
"""Read-only validation of a GitHub AI Task issue body (Markdown or form-generated)."""
import argparse
from pathlib import Path
import re
import sys

REQUIRED = (
    "Agent-ID", "Execution-Mode", "Launcher", "Activation-State",
    "Vision-Revision", "Instruction-Revision", "Task-State",
    "Allowed-Paths", "Forbidden-Paths", "Objective", "Acceptance",
)
MODES = {"NATIVE_SUBAGENT", "EXTERNAL_CHAT", "DIRECT_ORCHESTRATOR", "QUEUED"}
LAUNCHERS = {"NATIVE_SUBAGENT": "orchestrator-runtime", "EXTERNAL_CHAT": "owner",
             "DIRECT_ORCHESTRATOR": "orchestrator", "QUEUED": "none"}
ACTIVATION = {"NOT_STARTED", "AWAITING_RUNTIME_START", "WAITING_FOR_OWNER_WAKEUP",
              "RUNNING", "COMPLETE", "BLOCKED"}
STATES = {"PROPOSED", "TRIAGED", "READY", "IN_PROGRESS", "BLOCKED", "IN_REVIEW"}
BACKLOG_STATES = {"PROPOSED", "TRIAGED"}
MISSING = {"", "none", "pending", "unassigned", "_no response_"}

def parse_issue(text):
    """Read canonical Key: value lines and GitHub issue-form ### Key sections."""
    fields = {}
    for match in re.finditer(r"^([A-Za-z][A-Za-z-]+):[ \t]*(.*)$", text, re.M):
        fields[match.group(1)] = match.group(2).strip()
    matches = list(re.finditer(r"^### ([A-Za-z][A-Za-z-]+)[ \t]*$", text, re.M))
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        fields[match.group(1)] = text[match.end():end].strip()
    return fields

def missing(value):
    return value.strip().lower() in MISSING

def validate(text):
    fields = parse_issue(text)
    errors = []
    task_state = fields.get("Task-State", "")
    for name in REQUIRED:
        # Backlog findings can exist before a Worker has been selected.
        if name == "Agent-ID" and task_state in BACKLOG_STATES:
            continue
        # QUEUED has a literal, required Launcher value of "none".
        if name == "Launcher" and fields.get("Execution-Mode") == "QUEUED" and fields.get(name) == "none":
            continue
        if missing(fields.get(name, "")):
            errors.append("Missing required field: " + name)
    mode = fields.get("Execution-Mode", "")
    if mode and mode not in MODES:
        errors.append("Invalid Execution-Mode: " + mode)
    if mode in LAUNCHERS and fields.get("Launcher", "") != LAUNCHERS[mode]:
        errors.append("Launcher must be " + LAUNCHERS[mode] + " for " + mode)
    state = fields.get("Activation-State", "")
    if state and state not in ACTIVATION:
        errors.append("Invalid Activation-State: " + state)
    if task_state and task_state not in STATES:
        errors.append("Invalid Task-State: " + task_state)
    revision = fields.get("Instruction-Revision", "")
    if revision and not (revision.isdecimal() and int(revision) > 0):
        errors.append("Instruction-Revision must be a positive integer")
    if mode == "NATIVE_SUBAGENT" and state in {"RUNNING", "COMPLETE"}:
        if missing(fields.get("Run-Reference", "")):
            errors.append("Native running/completed work needs an observed Run-Reference")
    if mode == "EXTERNAL_CHAT" and state == "RUNNING":
        # An Issue body alone cannot prove owner-launched chat ACK.
        if missing(fields.get("Run-Reference", "")):
            errors.append("External RUNNING needs an ACK evidence Run-Reference")
    if task_state in BACKLOG_STATES:
        if mode != "QUEUED" or fields.get("Launcher", "") != "none":
            errors.append("Backlog PROPOSED/TRIAGED must be QUEUED with Launcher none")
        if state != "NOT_STARTED":
            errors.append("Backlog PROPOSED/TRIAGED cannot claim started execution")
    if task_state in {"READY", "IN_PROGRESS", "IN_REVIEW"}:
        branch = fields.get("Branch", "")
        if not re.fullmatch(r"task/\d+-[a-z0-9][a-z0-9-]*", branch):
            errors.append("Active task needs task/<issue-number>-<slug> Branch")
        if not re.fullmatch(r"[0-9a-fA-F]{40}", fields.get("Base-SHA", "")):
            errors.append("Active task needs a full 40-character Base-SHA")
    if task_state in {"READY", "IN_PROGRESS", "IN_REVIEW"} and missing(fields.get("Reviewer", "")):
        errors.append("Active task needs a named independent reviewer")
    if mode == "QUEUED" and task_state in {"READY", "IN_PROGRESS", "IN_REVIEW"}:
        errors.append("QUEUED backlog task cannot be READY, IN_PROGRESS or IN_REVIEW")
    return errors

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("issue_body", type=Path, help="Saved Markdown GitHub Issue body")
    args = parser.parse_args(argv)
    errors = validate(args.issue_body.read_text(encoding="utf-8"))
    for error in errors:
        print("ERROR: " + error, file=sys.stderr)
    if errors:
        return 1
    print("Issue contract: PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
