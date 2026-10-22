#!/usr/bin/env python3
"""Lightweight template structure validator. Not a product application test."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    'README.md', 'START-HERE.zh-HK.md', 'AGENTS.md',
    'agents/master.md', 'agents/worker.md', 'agents/capabilities.md',
    'agents/launch-prompts.md', 'specs/vision.md', 'specs/project.md', 'specs/acceptance.md', 'specs/architecture.md', 'ROADMAP.md',
    'memory/STATE.md', 'memory/DECISIONS.md',
    'templates/TASK.md', 'templates/HANDOFF.md', 'templates/REVIEW.md', 'templates/PROGRESS-LOG.md',
    'docs/WORKFLOW.md', 'docs/COORDINATION.md', 'docs/EXISTING-REPOSITORY.md',
    'docs/ACCEPTANCE.md', 'docs/SECURITY.md',
    '.github/ISSUE_TEMPLATE/ai-task.yml',
    '.github/PULL_REQUEST_TEMPLATE.md',
    '.github/workflows/template-checks.yml'
]

def check_structure(root=ROOT):
    problems = []
    for name in REQUIRED:
        path = root / name
        if not path.is_file():
            problems.append(f'Missing required file: {name}')
        elif not path.read_text(encoding='utf-8').strip():
            problems.append(f'Empty required file: {name}')
    return problems

if __name__ == '__main__':
    errors = check_structure()
    if errors:
        for error in errors:
            print(f'ERROR: {error}', file=sys.stderr)
        sys.exit(1)
    print(f'Template integrity: PASS ({len(REQUIRED)} required files checked)')
    print('Reminder: this does not test application functionality, security, or deployment.')
