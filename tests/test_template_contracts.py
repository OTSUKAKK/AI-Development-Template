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

    def test_product_vision_and_coordination(self):
        vision = (ROOT / 'specs/vision.md').read_text(encoding='utf-8')
        protocol = (ROOT / 'docs/COORDINATION.md').read_text(encoding='utf-8')
        roadmap = (ROOT / 'ROADMAP.md').read_text(encoding='utf-8')
        acceptance = (ROOT / 'specs/acceptance.md').read_text(encoding='utf-8')
        log = (ROOT / 'templates/PROGRESS-LOG.md').read_text(encoding='utf-8')
        issue = (ROOT / '.github/ISSUE_TEMPLATE/ai-task.yml').read_text(encoding='utf-8')
        self.assertIn('NOT APPROVED', vision)
        self.assertIn('Milestone', roadmap)
        self.assertIn('User Outcomes', acceptance)
        for token in ['Instruction-Revision','Agent-ID','Issue body','Issue comments']:
            self.assertIn(token, protocol)
        self.assertIn('cannot wake', protocol)
        self.assertIn('Instruction-Revision', log)
        self.assertIn('id: instruction_revision', issue)



    def test_agent_sizing_and_per_worker_prompts(self):
        master = (ROOT / 'agents/master.md').read_text(encoding='utf-8')
        prompts = (ROOT / 'agents/launch-prompts.md').read_text(encoding='utf-8')
        roster = (ROOT / 'agents/capabilities.md').read_text(encoding='utf-8')
        protocol = (ROOT / 'docs/COORDINATION.md').read_text(encoding='utf-8')
        owner = (ROOT / 'START-HERE.zh-HK.md').read_text(encoding='utf-8')
        task = (ROOT / 'templates/TASK.md').read_text(encoding='utf-8')
        for token in ['recommended_active_workers', 'confirmed_available_workers',
                      'assigned_active_workers', 'paste-ready launch prompt']:
            self.assertIn(token, master)
        for token in ['[REPOSITORY]', '[ID]', '[ISSUE-URL]', '[ROLE]',
                      'one distinct launch prompt']:
            self.assertIn(token, prompts)
        self.assertIn('AWAITING_LAUNCH', roster)
        self.assertIn('First-time team provisioning', protocol)
        self.assertIn('shared', protocol)
        self.assertIn('唔需要一開始自行決定', owner)
        self.assertIn('Instruction-Revision', task)


    def test_repo_url_minimal_orchestrator_bootstrap(self):
        launch = (ROOT / 'agents/launch-prompts.md').read_text(encoding='utf-8')
        master = (ROOT / 'agents/master.md').read_text(encoding='utf-8')
        agents = (ROOT / 'AGENTS.md').read_text(encoding='utf-8')
        setup = (ROOT / 'docs/SETUP.md').read_text(encoding='utf-8')
        owner = (ROOT / 'START-HERE.zh-HK.md').read_text(encoding='utf-8')
        self.assertIn('[GITHUB_REPOSITORY_URL]', launch)
        self.assertIn('Minimal Orchestrator launch', launch)
        self.assertIn('individualized external-chat prompts', launch)
        self.assertIn('only for tasks needing owner wakeup', launch)
        self.assertIn('Repository-driven bootstrap', master)
        self.assertIn('Formal public releases require explicit product-owner approval', agents)
        self.assertIn('one-line URL-based owner prompt', setup)
        self.assertIn('平日只需一句啟動', owner)


    def test_hybrid_dispatch_contract(self):
        mode = (ROOT / 'docs/AGENT-EXECUTION-MODES.md').read_text(encoding='utf-8')
        master = (ROOT / 'agents/master.md').read_text(encoding='utf-8')
        protocol = (ROOT / 'docs/COORDINATION.md').read_text(encoding='utf-8')
        prompt = (ROOT / 'agents/launch-prompts.md').read_text(encoding='utf-8')
        for token in ['NATIVE_SUBAGENT', 'EXTERNAL_CHAT', 'DIRECT_ORCHESTRATOR',
                      'QUEUED', 'WAITING_FOR_OWNER_WAKEUP', 'Run-Reference',
                      'independent review']:
            self.assertIn(token, mode.lower() if token == 'independent review' else mode)
        self.assertIn('real available delegate/subagent invocation tools', master)
        self.assertIn('Execution-Mode:', protocol)
        self.assertIn('OWNER ACTION REQUIRED', prompt)
        self.assertIn('docs/AGENT-EXECUTION-MODES.md', (ROOT / 'AGENTS.md').read_text(encoding='utf-8'))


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
