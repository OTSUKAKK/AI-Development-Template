#!/usr/bin/env python3
"""Read-only dispatch preflight for an exported JSON snapshot of GitHub Issues.

This NEVER invokes AI sessions, edits GitHub, schedules work or grants permissions.
"""
import argparse
import json
from pathlib import Path
import sys

MODES = {"NATIVE_SUBAGENT", "EXTERNAL_CHAT", "DIRECT_ORCHESTRATOR", "QUEUED"}
PRIORITY = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}

def normalize_path(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("allowed_paths must contain non-empty path strings")
    return value.strip().lstrip("./").rstrip("/")

def paths_conflict(first, second):
    """Conservative directory/path overlap; globs are treated as unsafe for parallel use."""
    for a in first:
        for b in second:
            if "*" in a or "*" in b or a == b or a.startswith(b + "/") or b.startswith(a + "/"):
                return True
    return False

def preflight(snapshot):
    if not isinstance(snapshot, dict) or not isinstance(snapshot.get("issues"), list):
        raise ValueError("Expected object with issues array")
    capacity = snapshot.get("worker_capacity", 0)
    reviewers = snapshot.get("reviewer_capacity", 0)
    if type(capacity) is not int or capacity < 0 or type(reviewers) is not int or reviewers < 0:
        raise ValueError("worker_capacity and reviewer_capacity must be nonnegative integers")
    completed = snapshot.get("completed_issue_numbers", [])
    if not isinstance(completed, list) or any(type(n) is not int for n in completed):
        raise ValueError("completed_issue_numbers must be a list of integers")
    completed = set(completed)
    prepared = []
    seen = set()
    held = []
    for issue in snapshot["issues"]:
        if not isinstance(issue, dict):
            raise ValueError("Every issue must be an object")
        number = issue.get("number")
        if type(number) is not int or number <= 0 or number in seen:
            raise ValueError("Issue numbers must be unique positive integers")
        seen.add(number)
        mode = issue.get("execution_mode", "QUEUED")
        if mode not in MODES:
            raise ValueError("Invalid mode for issue #" + str(number))
        dependencies = issue.get("depends_on", [])
        if not isinstance(dependencies, list) or any(type(n) is not int for n in dependencies):
            raise ValueError("depends_on must be integer Issue numbers")
        paths = issue.get("allowed_paths", [])
        if not isinstance(paths, list) or not paths:
            held.append({"issue": number, "reason": "missing scoped allowed_paths"})
            continue
        paths = [normalize_path(p) for p in paths]
        reason = None
        if issue.get("task_state") != "READY":
            reason = "not READY"
        elif not set(dependencies).issubset(completed):
            reason = "dependencies not verified completed"
        elif mode == "QUEUED":
            reason = "mode QUEUED"
        elif mode == "NATIVE_SUBAGENT" and not issue.get("native_runner_verified", False):
            reason = "native runtime not verified"
        if reason:
            held.append({"issue": number, "reason": reason})
            continue
        prepared.append((PRIORITY.get(issue.get("priority", "P3"), 4), number, paths, mode))
    prepared.sort()
    limit = min(capacity, reviewers)
    selected = []
    selected_paths = []
    owner_wakeups = []
    for _, number, paths, mode in prepared:
        if len(selected) >= limit:
            held.append({"issue": number, "reason": "insufficient worker/reviewer capacity"})
        elif any(paths_conflict(paths, other) for other in selected_paths):
            held.append({"issue": number, "reason": "write path overlap with selected Issue"})
        else:
            selected.append(number)
            selected_paths.append(paths)
            if mode == "EXTERNAL_CHAT":
                owner_wakeups.append(number)
    return {
        "selected_issue_numbers": selected,
        "owner_wakeup_required": owner_wakeups,
        "held": sorted(held, key=lambda x: x["issue"]),
        "auto_started": False,
        "note": "Planning preflight only. Reconfirm live Issue revision, permissions, ACK and CI before real dispatch."
    }

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path, help="Locally exported JSON task snapshot (not a live GitHub read)")
    args = parser.parse_args(argv)
    try:
        report = preflight(json.loads(args.snapshot.read_text(encoding="utf-8")))
    except (ValueError, OSError) as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
