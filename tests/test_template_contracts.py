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

    def test_agent_count_is_not_hardcoded(self):
        targets = ['README.md', 'START-HERE.zh-HK.md', 'agents/master.md',
                   'agents/worker.md', 'agents/launch-prompts.md',
                   'agents/capabilities.md', '.github/ISSUE_TEMPLATE/ai-task.yml']
        import re
        for target in targets:
            text = (ROOT / target).read_text(encoding='utf-8')
            self.assertNotRegex(text, re.compile(r'(five.agent|5[ -]?AI|four ChatGPT|A / B / C / D|Free A[-–]D)', re.I), target)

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
