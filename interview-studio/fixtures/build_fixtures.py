"""Build only fictional data. Nothing here describes a real candidate or job."""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from core.engine import append_event, canonical_fingerprint, import_passport, new_session, report

AT = "2026-12-12T09:00:00Z"


def passport():
    return {
        "schema_version": "4.0",
        "profile": {"name": "Alex Example (fictional)", "headline": "People operations coordinator",
                    "location": "Example City", "contact": [], "work_rights": None},
        "preferences": {
            "target_directions": ["People operations"], "locations": ["Example City"],
            "remote_preference": "unknown", "salary_minimum": None, "currency": "AUD",
            "employment_types": ["permanent"], "excluded_employers": [], "excluded_role_patterns": [],
            "selectivity": "focused", "source_preferences": {"strategy": "automatic", "preferred": [], "excluded": []},
            "document_preferences": {"format_mode": "smart_default", "reference_template_name": None,
                                     "page_strategy": "adaptive", "section_order": [], "additional_sections": [],
                                     "omitted_sections": [], "cover_letter_mode": "paired", "style_notes": []},
        },
        "source_documents": [{"source_id": "SRC-FICTIONAL-CV", "name": "Fictional CV",
                              "source_type": "current_cv", "target_directions": ["People operations"],
                              "is_primary": True, "ingested_at": AT}],
        "evidence": [{"evidence_id": "EV-FICTIONAL-01", "claim": "Coordinated onboarding checklists.",
                      "safe_wording": "I coordinated onboarding checklists.", "source_type": "current_cv",
                      "source_name": "Fictional CV", "source_excerpt": "Coordinated onboarding checklists.",
                      "confidence": "source_only", "restrictions": ["Do not claim HRIS ownership or invented outcomes."],
                      "role_relevance": ["People operations"], "captured_at": AT}],
        "role_history": [], "application_events": [], "corrections": [], "feedback": [], "updated_at": AT,
    }


def plan():
    text = "Coordinate accurate onboarding. Explain process decisions to stakeholders."
    first = "Coordinate accurate onboarding."
    second = "Explain process decisions to stakeholders."
    requirements = []
    for index, quote in enumerate((first, second), 1):
        start = text.index(quote)
        requirements.append({"requirement_id": f"REQ-{index}", "text": quote, "essential": True,
                             "basis": "explicit", "inference_reason": None,
                             "evidence_requirement": "transfer_acceptable",
                             "source_spans": [{"source_id": "SRC-JD", "start": start, "end": start + len(quote), "quote": quote}]})
    competencies, rubrics, families, questions = [], [], [], []
    for number, name in ((1, "Onboarding judgment"), (2, "Stakeholder communication")):
        cid = f"COMP-{number}"
        competencies.append({"competency_id": cid, "name": name, "definition": f"Demonstrates {name.lower()} at coordinator level.",
                             "critical": True, "requirement_ids": [f"REQ-{number}"], "weight": 1, "weight_rationale": None})
        rubric = {"rubric_id": f"RUB-{number}", "version": "1", "competency_id": cid, "weight_rationale": None,
                  "criteria": [
                      {"criterion_id": "relevance", "name": "Answers the role-specific question", "weight": 1,
                       "anchors": {"1": "No relevant approach described.", "2": "Some relevance, major gaps.", "3": "A workable relevant approach.", "4": "A clear approach with reasons.", "5": "A precise approach with relevant limitations."}},
                      {"criterion_id": "reasoning", "name": "Explains decisions and boundaries", "weight": 1,
                       "anchors": {"1": "No decision reasoning supplied.", "2": "Names an action without explaining it.", "3": "Explains the main decision.", "4": "Explains trade-offs and escalation.", "5": "Explains trade-offs, checks and learning."}},
                  ]}
        rubric["fingerprint"] = canonical_fingerprint(rubric)
        rubrics.append(rubric)
        # Five distinct families per competency allow practice and two held-out runs.
        for variant in range(5):
            fid = f"FAM-{number}-{variant}"
            families.append({"family_id": fid, "competency_id": cid, "purpose": f"Independent scenario {variant} for {name.lower()}."})
            questions.append({"question_id": f"Q-{number}-{variant}", "family_id": fid,
                              "text": f"Fictional scenario {variant}: how would you demonstrate {name.lower()} when a deadline conflicts with accuracy?",
                              "type": "situational", "modes": ["practice", "diagnostic", "assessment"],
                              "rubric_id": f"RUB-{number}", "rubric_version": "1"})
    return {"schema_version": "1.0", "plan_id": "PLAN-FICTIONAL", "created_at": AT,
            "title": "Fictional people operations preparation", "synthetic": True,
            "candidate": import_passport(passport()),
            "sources": [{"source_id": "SRC-JD", "kind": "job_description", "name": "Fictional job description",
                         "uri": "https://example.org/fictional-role", "retrieved_at": AT,
                         "text": text, "fingerprint": canonical_fingerprint(text)}],
            "requirements": requirements, "competencies": competencies,
            "evidence_map": [{"requirement_id": "REQ-1", "status": "direct", "evidence_ids": ["EV-FICTIONAL-01"], "note": "Candidate-provided CV claim; not independently verified."},
                             {"requirement_id": "REQ-2", "status": "adjacent", "evidence_ids": ["EV-FICTIONAL-01"], "note": "Onboarding coordination is adjacent; specific stakeholder example needs preparation."}],
            "rubrics": rubrics, "question_families": families, "questions": questions,
            "prior_exposed_family_ids": [],
            "readiness_policy": {"critical_min_families": 2, "other_min_families": 1,
                                 "minimum_coverage": 0.8, "target_rating": 3,
                                 "require_resolved_essential_evidence": True,
                                 "policy_status": "proposed_unvalidated_coaching_policy"},
            "modules": [{"module_id": "MOD-1", "title": "Your role evidence", "competency_ids": ["COMP-1", "COMP-2"],
                         "learning_objective": "Explain confirmed examples and identify missing details.", "source_ids": ["SRC-JD"]}]}


def event(session, kind, payload):
    return {"event_id": f"EVENT-{len(session['events']) + 1}", "at": AT, "type": kind, "payload": payload}


def add(p, session, kind, payload):
    return append_event(p, session, event(session, kind, payload))


def start(p, session, run_id="RUN-1", mode="assessment"):
    return add(p, session, "run_started", {"run_id": run_id, "mode": mode})


def answer(p, session, question_id="Q-1-0", run_id="RUN-1", score=3, attempt_id=None, text=None, input_mode="written", delivery=None, assistance="none"):
    q = next(q for q in p["questions"] if q["question_id"] == question_id)
    session = add(p, session, "question_presented", {"run_id": run_id, "question_id": question_id})
    presentation_id = session["events"][-1]["event_id"]
    aid = attempt_id or f"ATT-{question_id}-{run_id}"
    revision = f"REV-{aid}"
    text = text or "I would check the missing information, explain the risk, and agree a safe next step."
    session = add(p, session, "attempt_submitted", {"attempt_id": aid, "presentation_event_id": presentation_id,
                  "transcript_revision_id": revision, "text": text, "input_mode": input_mode,
                  "capture_quality": "usable", "delivery": delivery, "assistance": assistance})
    if score is None:
        return session
    rubric = next(r for r in p["rubrics"] if r["rubric_id"] == q["rubric_id"])
    payload = {"rating_id": f"RATE-{aid}", "attempt_id": aid, "transcript_revision_id": revision,
               "rubric_id": q["rubric_id"], "rubric_version": q["rubric_version"],
               "evaluator": {"kind": "human", "identifier": "fictional-fixture-author", "version": "1"},
               "status": "rated", "criteria": [{"criterion_id": c["criterion_id"], "rating": score,
                   "rationale": "Synthetic supplied rating for contract testing, not model evaluation.",
                   "evidence_status": "demonstrated" if score > 1 else "not_demonstrated",
                   "evidence_spans": [{"start": 0, "end": len(text), "quote": text}]} for c in rubric["criteria"]],
               "feedback_claims": [], "unsupported_claims": []}
    return add(p, session, "rating_recorded", payload)


def completed_session(p=None, score=3):
    p = p or plan()
    session = start(p, new_session(p, "SESSION-FICTIONAL", AT))
    for qid in ("Q-1-0", "Q-1-1", "Q-2-0", "Q-2-1"):
        session = answer(p, session, qid, score=score)
    return add(p, session, "run_completed", {"run_id": "RUN-1"})


if __name__ == "__main__":
    p = plan()
    session = completed_session(p)
    for name, data in (("synthetic_passport_v4.json", passport()), ("synthetic_plan.json", p),
                       ("synthetic_session.json", session), ("synthetic_report.json", report(p, session))):
        (ROOT / "fixtures" / name).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
