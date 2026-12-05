"""Local no-dependency checks of the Issue form/contract validator."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_issue import parse_issue, validate

BASE = "a" * 40
BODY = f"""Agent-ID: worker-a
Execution-Mode: DIRECT_ORCHESTRATOR
Launcher: orchestrator
Activation-State: NOT_STARTED
Run-Reference: none
Vision-Revision: TEMPLATE-N/A
Instruction-Revision: 1
Task-State: READY
Branch: task/9-issue-contract
Base-SHA: {BASE}
Allowed-Paths: scripts/
Forbidden-Paths: .github/workflows/
Depends-On: none
Objective: Validate issues
Acceptance: Test passes
Reviewer: reviewer-b
"""

class IssueValidatorTests(unittest.TestCase):
    def test_valid_canonical_body(self):
        self.assertEqual(validate(BODY), [])

    def test_parse_github_form(self):
        self.assertEqual(parse_issue("### Agent-ID\n\nworker-a\n\n### Execution-Mode\n\nEXTERNAL_CHAT")["Execution-Mode"], "EXTERNAL_CHAT")

    def test_missing_fields(self):
        self.assertTrue(any("Objective" in x for x in validate(BODY.replace("Objective: Validate issues", ""))))

    def test_revision(self):
        self.assertTrue(any("positive integer" in x for x in validate(BODY.replace("Revision: 1", "Revision: 0"))))

    def test_native_requires_actual_run(self):
        content = BODY.replace("DIRECT_ORCHESTRATOR", "NATIVE_SUBAGENT").replace("Launcher: orchestrator", "Launcher: orchestrator-runtime").replace("NOT_STARTED", "RUNNING")
        self.assertTrue(any("Run-Reference" in x for x in validate(content)))

    def test_queue_cannot_be_in_review(self):
        content = BODY.replace("DIRECT_ORCHESTRATOR", "QUEUED").replace("Launcher: orchestrator", "Launcher: none").replace("Task-State: READY", "Task-State: IN_REVIEW")
        self.assertTrue(any("QUEUED" in x for x in validate(content)))

    def test_triaged_backlog_allows_unassigned_and_pending(self):
        content = (BODY.replace("worker-a", "UNASSIGNED")
                       .replace("DIRECT_ORCHESTRATOR", "QUEUED")
                       .replace("Launcher: orchestrator", "Launcher: none")
                       .replace("Task-State: READY", "Task-State: TRIAGED")
                       .replace("Branch: task/9-issue-contract", "Branch: pending")
                       .replace("Base-SHA: " + BASE, "Base-SHA: pending")
                       .replace("Reviewer: reviewer-b", "Reviewer: pending"))
        self.assertEqual(validate(content), [])

    def test_proposed_investigation_is_not_a_ready_task(self):
        content = (BODY.replace("worker-a", "UNASSIGNED")
                       .replace("DIRECT_ORCHESTRATOR", "QUEUED")
                       .replace("Launcher: orchestrator", "Launcher: none")
                       .replace("Task-State: READY", "Task-State: PROPOSED")
                       .replace("Branch: task/9-issue-contract", "Branch: pending")
                       .replace("Base-SHA: " + BASE, "Base-SHA: pending"))
        self.assertEqual(validate(content), [])

    def test_unassigned_or_queued_ready_task_rejected(self):
        content = (BODY.replace("worker-a", "UNASSIGNED")
                       .replace("DIRECT_ORCHESTRATOR", "QUEUED")
                       .replace("Launcher: orchestrator", "Launcher: none"))
        errors = validate(content)
        self.assertTrue(any("Agent-ID" in x for x in errors))
        self.assertTrue(any("QUEUED" in x for x in errors))

    def test_queued_launcher_is_required_and_must_be_none(self):
        content = (BODY.replace("DIRECT_ORCHESTRATOR", "QUEUED")
                       .replace("Task-State: READY", "Task-State: TRIAGED"))
        for value in ("", "pending", "owner"):
            with self.subTest(launcher=value):
                self.assertTrue(any("Launcher" in error for error in
                                    validate(content.replace("Launcher: orchestrator", "Launcher: " + value))))
        self.assertTrue(any("Launcher" in error for error in
                            validate(BODY.replace("Launcher: orchestrator", "Launcher: none"))))

    def test_backlog_cannot_claim_running(self):
        content = (BODY.replace("DIRECT_ORCHESTRATOR", "QUEUED")
                       .replace("Launcher: orchestrator", "Launcher: none")
                       .replace("Task-State: READY", "Task-State: TRIAGED")
                       .replace("NOT_STARTED", "RUNNING"))
        self.assertTrue(any("cannot claim started" in x for x in validate(content)))

    def test_issue_form_has_canonical_fields(self):
        form = (ROOT / ".github/ISSUE_TEMPLATE/ai-task.yml").read_text(encoding="utf-8")
        for token in ["id: assignee_role", "id: task_branch", "id: base_sha", "id: instruction_revision",
                      "label: Execution-Mode", "label: Activation-State", "label: Run-Reference",
                      "label: Vision-Revision", "label: Reviewer", "label: Audit-Source-SHA",
                      "label: Priority", "PROPOSED", "TRIAGED"]:
            self.assertIn(token, form)

if __name__ == "__main__":
    unittest.main()
