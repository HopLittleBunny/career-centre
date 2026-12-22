import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "tests" / "fixtures")]
from contracts import validate_role_dossier
from factory import role_dossier
from shortlist import estimate


class ShortlistTests(unittest.TestCase):
    def test_unknown_is_not_a_negative_or_a_point_estimate(self):
        role = role_dossier(decision="maybe")
        rows = role["requirement_map"]
        rows[0].update(assessment="unknown", evidence_ids=[])
        self.assertTrue(validate_role_dossier(role))
        role["shortlist_chance_percent"] = None
        self.assertEqual(validate_role_dossier(role), [])
        self.assertEqual(estimate(rows)["if_met"], 65)
        self.assertEqual(estimate(rows)["if_missing"], 5)
        self.assertIsNone(estimate(rows)["percent"])
        rows[0].update(assessment="direct", evidence_ids=["confirmed"])
        self.assertEqual(estimate(rows)["percent"], 65)
        self.assertTrue(validate_role_dossier(role))

    def test_confirmed_failure_dominates_another_unknown(self):
        role = role_dossier(decision="maybe")
        rows = role["requirement_map"]
        rows[0].update(assessment="gap", evidence_ids=[])
        rows[1].update(assessment="unknown", evidence_ids=[])
        self.assertEqual(estimate(rows), {"percent": 5})
        role["shortlist_chance_percent"] = 5
        self.assertTrue(validate_role_dossier(role))
        role.update(decision="skip", skip_reason="Essential skill absent")
        self.assertEqual(validate_role_dossier(role), [])

    def test_six_variants_order_and_repetition(self):
        base = [{"importance":"essential", "assessment":"direct"}]
        for importance, assessment, expected in [
            ("essential", "gap", 5), ("desirable", "gap", 60),
            ("essential", "direct", 70), ("essential", "unknown", None),
        ]:
            extra = {"importance":importance, "assessment":assessment}
            self.assertEqual(estimate(base+[extra])["percent"], expected)
            self.assertEqual(estimate([extra]+base+[extra]), estimate(base+[extra]))
        # A mention is not a requirement. An explicitly accepted equivalent is direct.
        self.assertEqual(estimate(base), {"percent":70})
        self.assertEqual(estimate(base*2), {"percent":70})

    def test_multiple_unknowns_and_no_evidence(self):
        unknown = {"importance":"essential", "assessment":"unknown"}
        self.assertEqual(estimate([unknown, unknown]), {"percent":None, "if_met":70, "if_missing":5})
        self.assertEqual(estimate([]), {"percent":None})
        self.assertEqual(estimate([{"importance":"desirable", "assessment":"direct"}]), {"percent":None})

    def test_no_credit_for_invented_evidence(self):
        role = role_dossier()
        role["requirement_map"][0]["evidence_ids"] = []
        self.assertTrue(validate_role_dossier(role))

    def test_explicit_priority_and_input_labels(self):
        rows = [{"importance": "Essential", "assessment": "DIRECT"}]
        self.assertEqual(estimate(rows + [{"importance":"important","assessment":"gap"}])["percent"],55)
        with self.assertRaises(ValueError):
            estimate([{"importance":"invalid","assessment":"direct"}])
