"""Smoke tests for reusable policy files, independent of product tech stack."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class TemplateContractTests(unittest.TestCase):
    def test_master_and_agents_present(self):
        for filename in ['master.md','worker.md','capabilities.md','launch-prompts.md']:
            self.assertTrue((ROOT / 'agents' / filename).is_file(), filename)

    def test_required_workflow_docs(self):
        for relative in ['AGENTS.md','docs/WORKFLOW.md','docs/SECURITY.md','docs/ACCEPTANCE.md']:
            self.assertGreater(len((ROOT / relative).read_text(encoding='utf-8')), 200)

    def test_ci_disclaims_product_verification(self):
        workflow = (ROOT / '.github/workflows/template-checks.yml').read_text(encoding='utf-8').lower()
        self.assertIn('not application ci', workflow)
        self.assertIn('permissions:', workflow)

    def test_agent_roles_scale(self):
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        task_form = (ROOT / '.github/ISSUE_TEMPLATE/ai-task.yml').read_text(encoding='utf-8')
        self.assertIn('team-size-independent', readme)
        self.assertIn('agents/worker.md', readme + (ROOT / 'AGENTS.md').read_text(encoding='utf-8'))
        self.assertIn('id: assignee_role', task_form)
        self.assertIn('type: input', task_form)

    def test_task_branch_and_failure_policy(self):
        agents = (ROOT / 'AGENTS.md').read_text(encoding='utf-8')
        workflow = (ROOT / 'docs/WORKFLOW.md').read_text(encoding='utf-8')
        worker = (ROOT / 'agents/worker.md').read_text(encoding='utf-8')
        issue_form = (ROOT / '.github/ISSUE_TEMPLATE/ai-task.yml').read_text(encoding='utf-8')
        pr_form = (ROOT / '.github/PULL_REQUEST_TEMPLATE.md').read_text(encoding='utf-8')
        for content in (agents, workflow):
            self.assertIn('One Task', content)
            self.assertIn('One Branch', content)
            self.assertIn('Independent Review', content)
            self.assertIn('DIAGNOSTICS_UNAVAILABLE', content)
        self.assertIn('fresh branch per Issue', worker)
        self.assertIn('id: task_branch', issue_form)
        self.assertIn('id: base_sha', issue_form)
        self.assertIn('Closes #...', pr_form)

    def test_existing_repository_guide(self):
        guide = (ROOT / 'docs/EXISTING-REPOSITORY.md').read_text(encoding='utf-8')
        self.assertIn('upstream', guide.lower())
        self.assertIn('license', guide.lower())

    def test_handoff_keeps_unexecuted_tests_explicit(self):
        handoff = (ROOT / 'templates/HANDOFF.md').read_text(encoding='utf-8')
        self.assertIn('NOT RUN', handoff)
        self.assertIn('Base commit', handoff)

if __name__ == '__main__':
    unittest.main()
