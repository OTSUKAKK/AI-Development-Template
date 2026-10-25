"""Pure offline planning checks; no GitHub or AI runtime calls."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from dispatch_preflight import preflight, paths_conflict

def item(number, paths, **overrides):
    data = {"number": number, "task_state": "READY",
            "execution_mode": "DIRECT_ORCHESTRATOR",
            "allowed_paths": paths, "depends_on": [], "priority": "P1"}
    data.update(overrides)
    return data

class DispatchPreflightTests(unittest.TestCase):
    def test_nonoverlapping_ready_tasks(self):
        report = preflight({"worker_capacity": 2, "reviewer_capacity": 2,
                            "issues": [item(1, ["docs/a.md"]), item(2, ["src/b.py"])]})
        self.assertEqual(report["selected_issue_numbers"], [1, 2])
        self.assertFalse(report["auto_started"])

    def test_dependencies_and_write_overlap(self):
        report = preflight({"worker_capacity": 3, "reviewer_capacity": 3,
                            "issues": [item(1, ["src/"]), item(2, ["src/b.py"]),
                                       item(3, ["docs/x"], depends_on=[8])]})
        self.assertEqual(report["selected_issue_numbers"], [1])
        self.assertEqual(len(report["held"]), 2)

    def test_runner_must_be_proven(self):
        report = preflight({"worker_capacity": 1, "reviewer_capacity": 1,
                            "issues": [item(1, ["src/x"], execution_mode="NATIVE_SUBAGENT")]})
        self.assertEqual(report["selected_issue_numbers"], [])

    def test_owner_wakeup_is_visible_not_automatic(self):
        report = preflight({"worker_capacity": 1, "reviewer_capacity": 1,
                            "issues": [item(3, ["docs/x"], execution_mode="EXTERNAL_CHAT")]})
        self.assertEqual(report["owner_wakeup_required"], [3])
        self.assertFalse(report["auto_started"])

    def test_no_reviewer_capacity(self):
        report = preflight({"worker_capacity": 2, "reviewer_capacity": 0,
                            "issues": [item(1, ["src/a"])]})
        self.assertEqual(report["selected_issue_numbers"], [])

    def test_path_prefix_boundary(self):
        self.assertTrue(paths_conflict(["src"], ["src/a.py"]))
        self.assertFalse(paths_conflict(["src2"], ["src/a.py"]))
        self.assertTrue(paths_conflict(["src/*.py"], ["docs/readme.md"]))

    def test_duplicate_and_bad_capacities(self):
        with self.assertRaises(ValueError):
            preflight({"worker_capacity": 2, "reviewer_capacity": 2, "issues": [item(1, ["a"]), item(1, ["b"])]})
        with self.assertRaises(ValueError):
            preflight({"worker_capacity": True, "reviewer_capacity": 2, "issues": []})

if __name__ == "__main__":
    unittest.main()
