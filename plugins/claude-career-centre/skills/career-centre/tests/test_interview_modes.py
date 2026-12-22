import unittest
from pathlib import Path

class InterviewRoutes(unittest.TestCase):
    def test_four_modes(self):
        root=Path(__file__).resolve().parents[1]
        entry=(root/'SKILL.md').read_text()
        guide=(root/'references/11_INTERVIEW_STUDIO.md').read_text()
        for doc in [entry,guide]:
            self.assertIn("Teach me · Practise with me · Interview me · Final hour",doc)
            self.assertNotIn("60–100 words",doc)
        for rule in ["counterexample", "one fresh understanding check", "no partial readiness score", "no automatic sync", "role and mode", "120 words"]:
            self.assertIn(rule, guide)
        self.assertNotIn("show two natural entry choices", guide)
        self.assertIn("End this mock without a score and switch modes?", entry)
        self.assertLess(entry.index("End this mock"), entry.index("A final-hour summary"))
