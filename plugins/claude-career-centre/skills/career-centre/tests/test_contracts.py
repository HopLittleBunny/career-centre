from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

SCRIPT_ROOT = Path(__file__).resolve().parents[1] / "scripts"
FIXTURE_ROOT = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(SCRIPT_ROOT))
sys.path.insert(0, str(FIXTURE_ROOT))

from contracts import (  # noqa: E402
    validate_application_pack,
    validate_career_passport,
    validate_role_dossier,
    validate_run_result,
)
from factory import (  # noqa: E402
    application_pack,
    career_passport,
    earlycareer_application_pack,
    earlycareer_role_dossier,
    midcareer_role_dossier,
    role_dossier,
    run_result,
)


class ContractTests(unittest.TestCase):
    def test_valid_fixtures_pass(self) -> None:
        self.assertEqual(validate_career_passport(career_passport()), [])
        self.assertEqual(validate_role_dossier(role_dossier()), [])
        self.assertEqual(validate_application_pack(application_pack()), [])
        self.assertEqual(validate_run_result(run_result()), [])
        self.assertEqual(validate_role_dossier(midcareer_role_dossier()), [])
        self.assertEqual(validate_role_dossier(earlycareer_role_dossier()), [])
        self.assertEqual(validate_application_pack(earlycareer_application_pack()), [])

    def test_cv_claim_cannot_be_upgraded_to_verified_without_corroboration(self) -> None:
        data = career_passport()
        data["evidence"][0]["confidence"] = "externally_corroborated"
        errors = validate_career_passport(data)
        self.assertTrue(any("external corroboration" in error or "CV-derived" in error for error in errors), errors)

    def test_apply_rejects_generic_or_closed_posting(self) -> None:
        data = role_dossier()
        data["identity"]["synthetic"] = False
        data["identity"]["exact_posting_url"] = "https://company.invalid/careers"
        data["identity"]["posting_status"] = "closed"
        data["identity"]["link_status"] = "generic"
        errors = validate_role_dossier(data)
        self.assertTrue(any("generic" in error.casefold() for error in errors), errors)
        self.assertTrue(any("open posting" in error for error in errors), errors)

    def test_skip_requires_reason(self) -> None:
        data = role_dossier(decision="skip")
        data["skip_reason"] = None
        errors = validate_role_dossier(data)
        self.assertTrue(any("skip_reason" in error for error in errors), errors)

    def test_cited_action_must_belong_to_the_candidate_and_task(self):
        for source, draft, allowed in [
            ("I coordinated testing and my director reviewed and approved the launch.", "Approved the launch.", False),
            ("I coordinated testing, but Priya reviewed and approved the launch.", "Approved the launch.", False),
            ("I coordinated testing while my director reviewed and approved the launch.", "Approved the launch.", False),
            ("I coordinated testing while my director reviewed and approved the launch.", "Coordinated testing.", True),
            ("My director reviewed and approved the launch, and I coordinated testing.", "Coordinated testing.", True),
            ("I coordinated testing and reviewed and approved the launch.", "Approved the launch.", True),
            ("I would have led design and approved the launch.", "Approved the launch.", False),
            ("I would have led design, but coordinated testing.", "Coordinated testing.", True),
            ("I would have led design, but actually approved the launch instead.", "Approved the launch.", True),
            ("I would have led design, but approved the launch across sites only if assigned.", "Approved the launch.", False),
            ("I approved the launch across sites if asked.", "Approved the launch.", False),
            ("My director actually approved the launch instead.", "Approved the launch.", False),
            ("I actually approved the launch.", "Approved the launch.", True),
            ("My director approved the launch.", "Actually approved the launch.", False),
            ("I coordinated testing and my director actually approved the launch.", "Approved the launch.", False),
            ("I approved the launch instead of the director.", "Approved the launch.", False),
            ("I approved the system that notifies users only if required.", "Approved the system.", True),
            ("I approved the system, which notifies users only if required.", "Approved the system.", True),
            ("My director approved the system.", "Approved the system that notifies users only if required.", False),
            ("I approved the system only if assigned.", "Approved the system.", False),
            ("I approved the system that can notify users only if required.", "Approved the system.", True),
            ("I approved the system that notified users if asked.", "Approved the system.", True),
            ("My director approved the system.", "Approved the system that automatically notifies users only if required.", False),
            ("I approved the launch for that team only if assigned.", "Approved the launch.", False),
            ("I approved the system only if assigned.", "Approved the system that can notify users if asked.", False),
            ("I approved that billing API.", "Approved the billing API.", True),
            ("I approved that payments dashboard.", "Approved the payments dashboard.", True),
            ("I approved that payments dashboard only if assigned.", "Approved the payments dashboard.", False),
            ("My director approved that payments dashboard.", "Approved the payments dashboard.", False),
            ("I approved that payments dashboard.", "Approved the billing dashboard.", False),
            ("I approved the system only if assigned that day.", "Approved the system.", False),
            ("I coordinated testing and never reviewed or approved the launch.", "Approved the launch.", False),
            ("I coordinated testing and did not review and approve the launch.", "Approved the launch.", False),
            ("I coordinated testing and my director signed off.", "Coordinated testing and approved the launch.", False),
            ("I coordinated training and workshops and approved the launch.", "Approved the launch.", True),
            ("I did not lead testing, but approved the launch.", "Approved the launch.", True),
            ("I would have led testing and my director reviewed, but approved the launch.", "Approved the launch.", False),
            ("My director reviewed and I approved the launch.", "Approved the launch.", True),
            ("I coordinated testing while we reviewed and approved the launch.", "Approved the launch.", False),
            ("I coordinated testing, but my director reviewed and I approved the launch.", "Approved the launch.", True),
            ("I’d have reviewed and approved the launch.", "Approved the launch.", False),
            ("I’d approved the launch.", "Approved the launch.", True),
            ("I helped the director who reviewed and approved the launch.", "Approved the launch.", False),
            ("I supported the director as she reviewed and approved the launch.", "Approved the launch.", False),
            ("I met the director who reviewed the launch, but I approved the launch.", "Approved the launch.", True),
            ("I covered leave, running rosters and daily meetings.", "Coordinated rosters and led daily meetings.", False),
            ("I ran rosters and daily meetings.", "Ran rosters and led daily meetings.", False),
            ("Priya led the audit. I ran the data checks.", "Led audit data checks.", False),
            ("I didn’t lead the launch. I ran testing.", "Led launch testing.", False),
            ("Asked if I would lead the rollout.", "Led rollout.", False),
            ("I led the rollout with Priya.", "Led the rollout.", False),
            ("I led the rollout with Priya.", "Led the rollout with Priya.", True),
            ("I coordinated the audit.", "Led the audit.", False),
            ("I managed accounts.", "Managed 50 accounts.", False),
            ("Our team built dashboards with Tableau.", "Built dashboards with Tableau.", False),
            ("Our team has built dashboards using Tableau.", "Built dashboards using Tableau.", False),
            ("My director built dashboards via Tableau.", "Built dashboards via Tableau.", False),
            ("I would have built dashboards with Tableau.", "Built dashboards with Tableau.", False),
            ("I built dashboards with Priya.", "Built dashboards.", False),
            ("I built dashboards using Tableau.", "Built dashboards using Tableau.", True),
            ("I built reports via Tableau.", "Built reports via Tableau.", True),
            ("I built reports via Tableau.", "Built reports using Tableau.", True),
            ("I built reports using Power BI.", "Built reports with Tableau.", False),
            ("Our team built dashboards. I built reports.", "Built dashboards.", False),
            ("I built reports using Tableau.", "Built reports and dashboards using Tableau.", False),
            ("Our team built sales forecasts. I built forecasts.", "Built sales forecasts.", False),
            ("I built dashboards with Tableau. Our team built retention dashboards with Tableau.",
             "Built retention dashboards with Tableau.", False),
            ("Our team built customer retention dashboards with Tableau. I built reports using Tableau.",
             "Built customer retention dashboards and reports using Tableau.", False),
            ("Our team built customer retention dashboards with Tableau. I built reports using Tableau.",
             "Built reports and customer retention dashboards using Tableau.", False),
            ("I built customer retention dashboards with Tableau. I built reports using Tableau.",
             "Built reports and customer retention dashboards using Tableau.", True),
            ("I personally built dashboards using Tableau.", "Built dashboards with Tableau.", True),
            ("I would have personally built reports using Tableau.", "Built reports using Tableau.", False),
            ("I built reports using Tableau. I personally built the dashboards with Tableau as well as the reports.",
             "Built dashboards and reports using Tableau, with both reviewed by the team.", True),
            ("Our team built dashboards. I built the reports.", "Built reports.", True),
            ("I built reports with Tableau.", "Built dashboards with Tableau.", False),
            ("I led training. I ran meetings.", "Led meetings.", False),
            ("I ran the batch myself.", "Independently ran the batch.", False),
            ("I led four analysts through the audit.", "Led four analysts through the audit.", True),
            ("I ran rosters and led daily meetings.", "Ran rosters and led daily meetings.", True),
            ("Led a 6-person onboarding squad and approved sign-offs.", "Led a 6-person onboarding squad.", True),
            ("Running rosters and daily meetings.", "Ran rosters and daily meetings.", True),
            ("I independently checked 300 records.", "Independently checked 300 records.", True),
        ]:
            with self.subTest(source=source, draft=draft):
                data = application_pack()
                ev = dict(data["evidence"][0], evidence_id="EV-TEST", source_excerpt=source, safe_wording=draft)
                data["evidence"].append(ev)
                section = next(s for s in data["cv"]["sections"] if s["type"] == "experience")
                section["items"][0]["bullets"].append({"evidence_ids": ["EV-TEST"], "text": draft})
                errors = validate_application_pack(data)
                if allowed:
                    self.assertEqual(errors, [])
                else:
                    self.assertTrue(any("source excerpt" in e and "bullets" in e for e in errors), errors)

    def test_unknown_evidence_id_blocks_application_pack(self) -> None:
        data = application_pack()
        data["cv"]["sections"][0]["items"][0]["evidence_ids"] = ["EV-NOT-REAL"]
        errors = validate_application_pack(data)
        self.assertTrue(any("unknown evidence" in error for error in errors), errors)

    def test_missing_paired_cover_letter_is_invalid(self) -> None:
        data = application_pack()
        data["cover_letter"]["enabled"] = False
        errors = validate_application_pack(data)
        self.assertTrue(any("paired cover letter" in error for error in errors), errors)

    def test_two_page_pack_requires_one_controlled_break(self) -> None:
        data = application_pack(page_target=2)
        for section in data["cv"]["sections"]:
            section["page_break_before"] = False
        errors = validate_application_pack(data)
        self.assertTrue(any("controlled page break" in error for error in errors), errors)

    def test_duplicate_roles_are_rejected(self) -> None:
        data = run_result()
        data["roles"].append(copy.deepcopy(data["roles"][0]))
        errors = validate_run_result(data)
        self.assertTrue(any("duplicate" in error.casefold() for error in errors), errors)

    def test_success_no_pack_rejects_pack_request(self) -> None:
        data = run_result(status="SUCCESS_NO_PACK")
        errors = validate_run_result(data)
        self.assertTrue(any("SUCCESS_NO_PACK" in error for error in errors), errors)

    def test_reference_format_requires_a_named_reference(self) -> None:
        data = application_pack()
        data["document_settings"]["template"] = "reference"
        errors = validate_application_pack(data)
        self.assertTrue(any("reference_template_name" in error for error in errors), errors)

    def test_unconfirmed_feedback_is_valid_local_learning_state(self) -> None:
        data = career_passport()
        data["feedback"].append(
            {
                "feedback_id": "FB-SYNTH-001",
                "category": "document",
                "statement": "Consider moving projects above education.",
                "confirmed": False,
                "recorded_at": "2026-07-14T10:00:00+08:00",
            }
        )
        self.assertEqual(validate_career_passport(data), [])


if __name__ == "__main__":
    unittest.main()
