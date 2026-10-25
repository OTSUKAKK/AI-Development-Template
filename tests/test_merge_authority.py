"""Static policy checks prevent accidental drift across merge instructions."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class MergeAuthorityTests(unittest.TestCase):
    def test_canonical_policy_cross_referenced(self):
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        workflow = (ROOT / "docs/WORKFLOW.md").read_text(encoding="utf-8")
        self.assertIn("docs/MERGE-AUTHORITY.md", agents)
        self.assertIn("docs/MERGE-AUTHORITY.md", workflow)

    def test_owner_release_and_review_distinct(self):
        policy = (ROOT / "docs/MERGE-AUTHORITY.md").read_text(encoding="utf-8")
        for term in ["recorded standing owner delegation", "independent review",
                     "explicit owner approval", "NOT VERIFIED", "documentation-only",
                     "Formal production release", "DO NOT MERGE"]:
            self.assertIn(term, policy)

    def test_quota_deferral_is_not_success(self):
        policy = (ROOT / "docs/MERGE-AUTHORITY.md").read_text(encoding="utf-8")
        self.assertIn("DEFERRED", policy)
        self.assertIn("not GitHub Actions PASS", policy)
        self.assertIn("head SHA", policy)

if __name__ == "__main__":
    unittest.main()
