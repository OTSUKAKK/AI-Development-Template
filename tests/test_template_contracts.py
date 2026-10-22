"""Smoke tests for reusable policy files, independent of product tech stack."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class TemplateContractTests(unittest.TestCase):
    def test_master_and_agents_present(self):
        for filename in ['master.md','agent-a.md','agent-b.md','agent-c.md','agent-d.md']:
            self.assertTrue((ROOT / 'agents' / filename).is_file(), filename)

    def test_required_workflow_docs(self):
        for relative in ['AGENTS.md','docs/WORKFLOW.md','docs/SECURITY.md','docs/ACCEPTANCE.md']:
            self.assertGreater(len((ROOT / relative).read_text(encoding='utf-8')), 200)

    def test_ci_disclaims_product_verification(self):
        workflow = (ROOT / '.github/workflows/template-checks.yml').read_text(encoding='utf-8').lower()
        self.assertIn('not application ci', workflow)
        self.assertIn('permissions:', workflow)

    def test_handoff_keeps_unexecuted_tests_explicit(self):
        handoff = (ROOT / 'templates/HANDOFF.md').read_text(encoding='utf-8')
        self.assertIn('NOT RUN', handoff)
        self.assertIn('Base commit', handoff)

if __name__ == '__main__':
    unittest.main()
