"""Boundary tests for evidence integrity and assessment validity, using fiction."""
from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "fixtures"))
from core.engine import (
    ContractError, append_event, canonical_fingerprint, import_passport,
    load_json, new_session, report, validate_plan, validate_session,
)
from build_fixtures import AT, add, answer, completed_session, event, passport, plan, start


class IntegrityTests(unittest.TestCase):
    def setUp(self):
        self.p = plan()
        self.s = start(self.p, new_session(self.p, "SESSION-TEST", AT))

    def unrecorded_rating(self):
        full = answer(self.p, self.s)
        base = copy.deepcopy(full)
        last = base["events"].pop()
        return base, {key: copy.deepcopy(last[key]) for key in ("event_id", "at", "type", "payload")}

    def test_passport_import_is_strict_and_does_not_mutate_source(self):
        source = passport()
        original = copy.deepcopy(source)
        imported = import_passport(source)
        imported["claims"][0]["safe_wording"] = "changed"
        self.assertEqual(source, original)
        source["schema_version"] = "3.0"
        with self.assertRaises(ContractError):
            import_passport(source)
        source = passport()
        source["profile"]["unsupported_field"] = "hidden"
        with self.assertRaises(ContractError):
            import_passport(source)

    def test_passport_provenance_must_exist(self):
        source = passport()
        source["source_documents"] = []
        with self.assertRaisesRegex(ContractError, "not registered"):
            import_passport(source)
        source = passport()
        source["evidence"][0]["source_excerpt"] = "   "
        with self.assertRaisesRegex(ContractError, "nonblank provenance"):
            import_passport(source)

    def test_canonical_fingerprint_and_duplicate_key_rejection(self):
        self.assertEqual(canonical_fingerprint({"a": 1, "b": "é"}), canonical_fingerprint({"b": "é", "a": 1}))
        with self.assertRaises(ContractError):
            canonical_fingerprint({"score": float("nan")})
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "ambiguous.json"
            path.write_text('{"score":1,"score":5}')
            with self.assertRaisesRegex(ContractError, "Duplicate"):
                load_json(path)

    def test_source_and_requirement_substrings_are_bound(self):
        p = copy.deepcopy(self.p)
        p["sources"][0]["text"] += " Changed"
        self.assertIn("fingerprint mismatch", " ".join(validate_plan(p)))
        p = copy.deepcopy(self.p)
        p["requirements"][0]["source_spans"][0]["quote"] = "Invented requirement"
        self.assertIn("actual substring", " ".join(validate_plan(p)))

    def test_candidate_claim_tampering_and_unknown_maps_fail(self):
        p = copy.deepcopy(self.p)
        p["candidate"]["claims"][0]["safe_wording"] = "I owned the global HR platform."
        self.assertIn("Claim fingerprint mismatch", " ".join(validate_plan(p)))
        p = copy.deepcopy(self.p)
        p["evidence_map"][0]["evidence_ids"] = ["EV-NONEXISTENT"]
        self.assertIn("unknown candidate claim", " ".join(validate_plan(p)))

    def test_evidence_map_is_complete_and_gaps_do_not_claim_evidence(self):
        p = copy.deepcopy(self.p)
        p["evidence_map"].pop()
        self.assertIn("cover every requirement", " ".join(validate_plan(p)))
        p = copy.deepcopy(self.p)
        p["evidence_map"][0]["status"] = "gap"
        self.assertIn("cannot claim matched evidence", " ".join(validate_plan(p)))

    def test_unequal_weights_require_rationale(self):
        p = copy.deepcopy(self.p)
        p["competencies"][0]["weight"] = 2
        self.assertIn("rationales", " ".join(validate_plan(p)))
        for competency in p["competencies"]:
            competency["weight_rationale"] = "Fictional role-specific priority established for this test."
        self.assertEqual(validate_plan(p), [])

    def test_append_is_immutable_and_hash_chain_detects_modification(self):
        before = copy.deepcopy(self.s)
        after = answer(self.p, self.s)
        self.assertEqual(self.s, before)
        self.assertEqual(after["events"][:len(before["events"])], before["events"])
        after["events"][2]["payload"]["text"] = "A different answer"
        self.assertIn("hash mismatch", " ".join(validate_session(self.p, after)))

    def test_backdated_event_and_duplicate_attempt_rejected(self):
        e = event(self.s, "question_presented", {"run_id": "RUN-1", "question_id": "Q-1-0"})
        e["at"] = "2020-01-01T00:00:00Z"
        with self.assertRaisesRegex(ContractError, "backwards"):
            append_event(self.p, self.s, e)
        s = answer(self.p, self.s, score=None)
        payload = copy.deepcopy(s["events"][-1]["payload"])
        with self.assertRaisesRegex(ContractError, "immutable and unique"):
            add(self.p, s, "attempt_submitted", payload)

    def test_rubric_version_and_plan_are_frozen(self):
        p = copy.deepcopy(self.p)
        p["rubrics"][0]["criteria"][0]["anchors"]["5"] = "A new scoring rule"
        p["rubrics"][0]["fingerprint"] = canonical_fingerprint({k: v for k, v in p["rubrics"][0].items() if k != "fingerprint"})
        self.assertEqual(validate_plan(p), [])
        self.assertIn("Plan fingerprint mismatch", " ".join(validate_session(p, self.s)))
        base, e = self.unrecorded_rating()
        e["payload"]["rubric_version"] = "2"
        with self.assertRaisesRegex(ContractError, "frozen rubric"):
            append_event(self.p, base, e)

    def test_rating_requires_all_criteria_and_real_spans(self):
        base, e = self.unrecorded_rating()
        e["payload"]["criteria"].pop()
        with self.assertRaisesRegex(ContractError, "every required criterion"):
            append_event(self.p, base, e)
        base, e = self.unrecorded_rating()
        e["payload"]["criteria"][0]["evidence_spans"][0]["quote"] = "A statement never made"
        with self.assertRaisesRegex(ContractError, "actual substring"):
            append_event(self.p, base, e)

    def test_ratings_are_only_one_to_five_and_unscored_is_not_zero(self):
        base, e = self.unrecorded_rating()
        e["payload"]["criteria"][0]["rating"] = 0
        with self.assertRaises(ContractError):
            append_event(self.p, base, e)
        base, e = self.unrecorded_rating()
        e["payload"]["status"] = "insufficient_evidence"
        with self.assertRaisesRegex(ContractError, "must not contain numeric"):
            append_event(self.p, base, e)
        e["payload"]["criteria"] = []
        s = append_event(self.p, base, e)
        self.assertIsNone(report(self.p, s)["observed_content_index"])
        self.assertIsNone(report(self.p, s)["attempts"][0]["content_index"])

    def test_boolean_and_nonfinite_scores_or_weights_are_rejected(self):
        for invalid in (True, False, float("nan"), float("inf"), -float("inf")):
            with self.subTest(value=str(invalid)):
                base, e = self.unrecorded_rating()
                e["payload"]["criteria"][0]["rating"] = invalid
                with self.assertRaises(ContractError):
                    append_event(self.p, base, e)
                p = copy.deepcopy(self.p)
                p["competencies"][0]["weight"] = invalid
                self.assertTrue(validate_plan(p))

    def test_unsupported_claims_and_expanded_feedback_are_rejected(self):
        base, e = self.unrecorded_rating()
        e["payload"]["unsupported_claims"] = [{"span": copy.deepcopy(e["payload"]["criteria"][0]["evidence_spans"][0]), "reason": "Unresolved in this test."}]
        with self.assertRaisesRegex(ContractError, "Unsupported claims"):
            append_event(self.p, base, e)
        base, e = self.unrecorded_rating()
        e["payload"]["feedback_claims"] = [{"evidence_id": "EV-FICTIONAL-01", "wording": "I led an international HRIS implementation."}]
        with self.assertRaisesRegex(ContractError, "changes approved"):
            append_event(self.p, base, e)

    def test_transcript_revision_invalidates_old_score_until_regraded(self):
        s = answer(self.p, self.s)
        aid = s["events"][-1]["payload"]["attempt_id"]
        old_rating = copy.deepcopy(s["events"][-1]["payload"])
        revised = "I would confirm the missing facts and explain the trade-off."
        s = add(self.p, s, "transcript_revised", {"attempt_id": aid, "transcript_revision_id": "REV-CORRECTED",
                "text": revised, "reason": "Corrected capture error", "kind": "capture_correction", "capture_quality": "usable"})
        self.assertIsNone(report(self.p, s)["observed_content_index"])
        old_rating["rating_id"] = "RATING-NEW"
        with self.assertRaisesRegex(ContractError, "current transcript revision"):
            add(self.p, s, "rating_recorded", old_rating)
        old_rating["transcript_revision_id"] = "REV-CORRECTED"
        for c in old_rating["criteria"]:
            c["evidence_spans"] = [{"start": 0, "end": len(revised), "quote": revised}]
        s = add(self.p, s, "rating_recorded", old_rating)
        self.assertEqual(report(self.p, s)["observed_content_index"], 50)

    def test_unusable_audio_is_unscored_and_written_audio_is_rejected(self):
        base, e = self.unrecorded_rating()
        aid = e["payload"]["attempt_id"]
        base = add(self.p, base, "transcript_revised", {"attempt_id": aid, "transcript_revision_id": "REV-BAD",
                    "text": "", "reason": "Audio capture failed", "kind": "capture_correction", "capture_quality": "unusable"})
        e["payload"]["transcript_revision_id"] = "REV-BAD"
        e["event_id"] = "EVENT-RATE-BAD"
        with self.assertRaises(ContractError):
            append_event(self.p, base, e)
        with self.assertRaisesRegex(ContractError, "Written answers"):
            answer(self.p, self.s, delivery={"basis": "supplied_audio_measurements", "duration_seconds": 10, "word_count": 20})


class ReadinessTests(unittest.TestCase):
    def setUp(self):
        self.p = plan()

    def test_practice_and_diagnostic_never_create_readiness(self):
        for mode in ("practice", "diagnostic"):
            s = start(self.p, new_session(self.p, f"SESSION-{mode}", AT), mode=mode)
            s = answer(self.p, s, score=5)
            r = report(self.p, s)
            self.assertEqual(r["status"], "no_assessment")
            self.assertIsNone(r["observed_content_index"])
            self.assertEqual(r["attempts"][0]["content_index"], 100)

    def test_exposed_family_is_blocked_within_and_across_sessions(self):
        s = start(self.p, new_session(self.p, "SESSION-PRACTICE", AT), mode="practice")
        s = answer(self.p, s)
        s = add(self.p, s, "run_completed", {"run_id": "RUN-1"})
        current = start(self.p, s, "RUN-2")
        with self.assertRaisesRegex(ContractError, "already exposed"):
            answer(self.p, current, run_id="RUN-2")
        carried = new_session(self.p, "SESSION-CARRIED", AT, [(self.p, s)])
        carried = start(self.p, carried)
        with self.assertRaisesRegex(ContractError, "already exposed"):
            answer(self.p, carried)

    def test_assessment_needs_two_distinct_families_per_critical_competency(self):
        s = start(self.p, new_session(self.p, "SESSION-PARTIAL", AT))
        s = answer(self.p, s, "Q-1-0", score=5)
        s = answer(self.p, s, "Q-2-0", score=5)
        s = add(self.p, s, "run_completed", {"run_id": "RUN-1"})
        r = report(self.p, s)
        self.assertEqual(r["observed_content_index"], 100)
        self.assertEqual(r["weighted_coverage"], 0)
        self.assertEqual(r["status"], "incomplete_assessment")
        self.assertTrue(all(c["coverage_status"] == "partial" for c in r["competencies"]))

    def test_policy_cannot_downgrade_to_zero_coverage_or_non_demonstration(self):
        for field, value in (("minimum_coverage", 0), ("target_rating", 1), ("critical_min_families", 1)):
            p = copy.deepcopy(self.p)
            p["readiness_policy"][field] = value
            self.assertTrue(validate_plan(p))

    def test_essential_gap_and_direct_only_adjacent_evidence_block_target(self):
        for status in ("gap", "unknown", "adjacent"):
            p = copy.deepcopy(self.p)
            p["evidence_map"][0]["status"] = status
            if status in {"gap", "unknown"}:
                p["evidence_map"][0]["evidence_ids"] = []
            else:
                p["requirements"][0]["evidence_requirement"] = "direct_experience"
            r = report(p, completed_session(p, score=5))
            self.assertEqual(r["status"], "essential_evidence_unresolved")
            self.assertEqual(r["observed_content_index"], 100)

    def test_later_failed_run_is_not_hidden_by_earlier_success(self):
        s = completed_session(self.p, score=5)
        self.assertEqual(report(self.p, s)["status"], "provisional_target_met")
        s = start(self.p, s, "RUN-2")
        self.assertEqual(report(self.p, s)["status"], "assessment_in_progress")
        self.assertIsNone(report(self.p, s)["observed_content_index"])
        for qid in ("Q-1-2", "Q-1-3", "Q-2-2", "Q-2-3"):
            s = answer(self.p, s, qid, "RUN-2", score=1)
        s = add(self.p, s, "run_completed", {"run_id": "RUN-2"})
        r = report(self.p, s)
        self.assertEqual(r["status"], "practice_needed")
        self.assertEqual(r["observed_content_index"], 0)
        self.assertEqual(r["latest_assessment_run_id"], "RUN-2")

    def test_closed_empty_newer_assessment_does_not_restore_old_success(self):
        s = completed_session(self.p, score=5)
        s = start(self.p, s, "RUN-EMPTY")
        s = add(self.p, s, "run_completed", {"run_id": "RUN-EMPTY"})
        r = report(self.p, s)
        self.assertEqual(r["status"], "incomplete_assessment")
        self.assertIsNone(r["observed_content_index"])
        self.assertEqual(r["weighted_coverage"], 0)

    def test_known_rubric_version_cannot_change_across_supplied_history(self):
        s = completed_session(self.p)
        p = copy.deepcopy(self.p)
        p["rubrics"][0]["criteria"][0]["anchors"]["3"] = "Changed expected proficiency."
        p["rubrics"][0]["fingerprint"] = canonical_fingerprint({k: v for k, v in p["rubrics"][0].items() if k != "fingerprint"})
        with self.assertRaisesRegex(ContractError, "increment its version"):
            new_session(p, "SESSION-NEW", AT, [(self.p, s)])

    def test_candidate_rewrite_never_recovers_independent_eligibility(self):
        s = completed_session(self.p, score=5)
        original = copy.deepcopy(s["events"][3]["payload"])
        aid = original["attempt_id"]
        text = "I would check the missing information, explain the risk, and agree a safe next step."
        s = add(self.p, s, "transcript_revised", {"attempt_id": aid, "transcript_revision_id": "REV-COACHED",
                    "text": text, "reason": "Rewrote answer after coaching", "kind": "candidate_rewrite", "capture_quality": "usable"})
        original.update({"rating_id": "RATE-REWRITE", "transcript_revision_id": "REV-COACHED"})
        s = add(self.p, s, "rating_recorded", original)
        r = report(self.p, s)
        self.assertEqual(r["status"], "incomplete_assessment")
        self.assertFalse(next(a for a in r["attempts"] if a["attempt_id"] == aid)["eligible_for_current_assessment"])

    def test_coached_or_unknown_new_run_cannot_borrow_old_good_results(self):
        for assistance in ("coached", "unknown"):
            with self.subTest(assistance=assistance):
                s = completed_session(self.p, score=5)
                s = start(self.p, s, "RUN-ASSISTED")
                for qid in ("Q-1-2", "Q-1-3", "Q-2-2", "Q-2-3"):
                    s = answer(self.p, s, qid, "RUN-ASSISTED", score=5, assistance=assistance)
                s = add(self.p, s, "run_completed", {"run_id": "RUN-ASSISTED"})
                r = report(self.p, s)
                self.assertEqual(r["status"], "incomplete_assessment")
                self.assertIsNone(r["observed_content_index"])
                self.assertEqual(r["weighted_coverage"], 0)
                for attempt in r["attempts"][-4:]:
                    self.assertEqual(attempt["content_index"], 100)
                    self.assertFalse(attempt["eligible_for_current_assessment"])
                    self.assertIn("coached" if assistance == "coached" else "assistance_unknown", attempt["assessment_exclusion_reasons"])

    def test_late_assistance_disclosure_is_monotonic_and_disqualifies(self):
        s = completed_session(self.p, score=5)
        aid = s["events"][2]["payload"]["attempt_id"]
        s = add(self.p, s, "attempt_assistance_recorded", {"attempt_id": aid, "assistance": "unknown", "reason": "Assistance status needs clarification."})
        self.assertEqual(report(self.p, s)["status"], "incomplete_assessment")
        s = add(self.p, s, "attempt_assistance_recorded", {"attempt_id": aid, "assistance": "coached", "reason": "A model answer was shown before responding."})
        with self.assertRaisesRegex(ContractError, "cannot be downgraded"):
            add(self.p, s, "attempt_assistance_recorded", {"attempt_id": aid, "assistance": "unknown", "reason": "Attempted downgrade."})
        with self.assertRaises(ContractError):
            add(self.p, s, "attempt_assistance_recorded", {"attempt_id": aid, "assistance": "none", "reason": "Attempted reset."})
        attempt = next(a for a in report(self.p, s)["attempts"] if a["attempt_id"] == aid)
        self.assertEqual(attempt["content_index"], 100)
        self.assertIn("coached", attempt["assessment_exclusion_reasons"])

    def test_delivery_does_not_affect_content(self):
        p = self.p
        s1 = start(p, new_session(p, "SESSION-A", AT))
        s2 = start(p, new_session(p, "SESSION-B", AT))
        s1 = answer(p, s1, input_mode="spoken", delivery={"basis": "supplied_audio_measurements", "duration_seconds": 10, "word_count": 20, "filler_count": 0})
        s2 = answer(p, s2, input_mode="spoken", delivery={"basis": "supplied_audio_measurements", "duration_seconds": 80, "word_count": 20, "filler_count": 12})
        self.assertEqual(report(p, s1)["observed_content_index"], report(p, s2)["observed_content_index"])
        self.assertEqual(report(p, s1)["attempts"][0]["delivery_observations"]["words_per_minute"], 120)

    def test_equal_competency_aggregation_is_not_question_count_weighted(self):
        s = start(self.p, new_session(self.p, "SESSION-WEIGHTS", AT))
        for qid in ("Q-1-0", "Q-1-1", "Q-1-2"):
            s = answer(self.p, s, qid, score=5)
        for qid in ("Q-2-0", "Q-2-1"):
            s = answer(self.p, s, qid, score=1)
        s = add(self.p, s, "run_completed", {"run_id": "RUN-1"})
        self.assertEqual(report(self.p, s)["observed_content_index"], 50)

    def test_fixtures_and_cli_validate_full_provenance(self):
        result = subprocess.run([sys.executable, str(ROOT / "core" / "cli.py"), "validate",
            "--plan", str(ROOT / "fixtures" / "synthetic_plan.json"),
            "--session", str(ROOT / "fixtures" / "synthetic_session.json"),
            "--passport", str(ROOT / "fixtures" / "synthetic_passport_v4.json")], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue(json.loads(result.stdout)["passed"])


if __name__ == "__main__":
    unittest.main()
