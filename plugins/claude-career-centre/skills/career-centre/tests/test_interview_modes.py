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

    def test_ownership_and_rehearsal(self):
        root = Path(__file__).resolve().parents[1]
        entry = (root / 'SKILL.md').read_text()
        safety = (root / 'references/03_EVIDENCE_SAFETY.md').read_text()
        guide = (root / 'references/11_INTERVIEW_STUDIO.md').read_text()
        for doc in (entry, safety):
            self.assertIn('unconfirmed purpose', doc)
        for doc in (entry, guide):
            self.assertIn('separate unscored practice', doc)
            self.assertIn('before giving a model answer', doc)
        rubric = (root / 'references/12_INTERVIEW_RUBRICS.md').read_text()
        self.assertIn('ownership accuracy', rubric)
        self.assertIn('70% is the ceiling', entry)

    def test_scope_of_candidate_claims(self):
        root = Path(__file__).resolve().parents[1]
        entry = (root / 'SKILL.md').read_text()
        top = entry.split('**Interview Studio on every turn')[0]
        self.assertIn('in the same sentence', top)
        self.assertIn('throughout their career', top)
        self.assertIn('each CV phrase and model interview answer', entry)
        self.assertIn('job, task or period described', entry)
        self.assertIn('Keep explicit negatives and confirmed experience', entry)
        safety = (root / 'references/03_EVIDENCE_SAFETY.md').read_text()
        self.assertIn('during those three weeks', safety)
        self.assertIn('four earlier direct reports', safety)

    def test_final_hour_preserves_the_evidence_boundary(self):
        root = Path(__file__).resolve().parents[1]
        for path in ('SKILL.md', 'references/17_INTERVIEW_COUNTDOWN.md'):
            brief = (root / path).read_text().split('**1 hour**.')[-1].split('For Final hour,')[-1].split('\n\n')[0]
            self.assertIn('unconfirmed link', brief)
            self.assertIn('confirmed', brief)

    def test_cv_and_interview_keep_the_same_claim(self):
        root = Path(__file__).resolve().parents[1]
        for path in ('SKILL.md', 'references/03_EVIDENCE_SAFETY.md'):
            rules = (root / path).read_text()
            with self.subTest(path=path):
                for boundary in ('supervision, leadership or batch count', 'actor, activity, unit and status', 'target', 'unknown'):
                    self.assertIn(boundary, rules)
        entry = (root / 'SKILL.md').read_text()
        self.assertIn('same task', entry.split('**Interview Studio on every turn')[0])
        self.assertIn('Keep “did” and “was allowed to” separate', entry.split('**Interview Studio on every turn')[0])
        self.assertIn('Change tense only', entry.split('**Interview Studio on every turn')[0])
        self.assertIn('Keep confirmed autonomy on its own task only', entry)
        self.assertIn('two viable roles', (root / 'SKILL.md').read_text())

    def test_filter_roles_before_matching_practice_examples(self):
        root = Path(__file__).resolve().parents[1]
        entry = (root / 'SKILL.md').read_text()
        guide = (root / 'references/11_INTERVIEW_STUDIO.md').read_text()
        for doc in (entry.split('**Interview Studio on every turn')[0], guide):
            with self.subTest(first_line=doc.splitlines()[0]):
                self.assertIn('Exclude Skip', doc)
                self.assertLess(doc.index('Exclude Skip'), doc.index('match examples'))
                self.assertIn('one remains', doc)
                self.assertIn('none remain', doc)
                self.assertIn('cancel the pending question', doc)
                self.assertIn('offer a new search or general practice and wait', doc)
                self.assertIn('“Next question” alone', doc)
                self.assertNotIn('or direct request for practice allows', doc)
                self.assertIn('reopen', doc)
        self.assertIn('Practice targets', entry.split('**Draft from the evidence')[0])
        self.assertIn('interview invitation', guide)
        self.assertIn('A and C', guide)
        self.assertIn('B and C', guide)
        self.assertIn('last decision', guide)

    def test_turn_contract_precedes_examples(self):
        root = Path(__file__).resolve().parents[1]
        entry = (root / 'SKILL.md').read_text().split('**When comparing jobs')[0]
        for doc in (entry, (root / 'references/11_INTERVIEW_STUDIO.md').read_text()):
            self.assertIn("What part was yours?", doc)
            self.assertIn("Confirming help ends the mock without a score.", doc)
            self.assertIn("six lines", doc)
            self.assertIn("no timetable", doc)
            self.assertIn("Final hour is a six-line pocket card", doc)
            self.assertIn("completed mock debrief", doc)
            self.assertIn("Final hour (6 lines, 60 words)", doc)
            self.assertLess(doc.index("Final hour (6 lines, 60 words)"), doc.index("Confirming help ends"))

    def test_final_card_example_fits_every_line(self):
        root = Path(__file__).resolve().parents[1]
        for path in ("SKILL.md", "references/11_INTERVIEW_STUDIO.md", "references/17_INTERVIEW_COUNTDOWN.md"):
            text = (root / path).read_text()
            self.assertIn("Example pocket card", text)
            lines = text.split("Example pocket card", 1)[1].split("\n\n", 1)[0].splitlines()[1:]
            self.assertEqual(len(lines), 6)
            self.assertTrue(all(1 < len(line.split()) <= 12 for line in lines))

    def test_first_attempt_withholds_the_solution(self):
        root = Path(__file__).resolve().parents[1]
        rules = (root / 'SKILL.md').read_text().split('**Ownership in interview answers.**')[1].split('\n\n')[0]
        self.assertIn('withhold the correct person, action and figures', rules)
        self.assertLess(rules.index('withhold'), rules.index('After the retry'))
        self.assertIn('on request', rules)
        for pattern in ('11_*', '13_*', '16_*'):
            guide = next((root / 'references').glob(pattern)).read_text()
            with self.subTest(pattern=pattern):
                self.assertIn('first retry', guide)
                for shortcut in ('Name who did what.', 'rewrite only if it helps', 'structure or phrase in the candidate'):
                    self.assertNotIn(shortcut, guide)
