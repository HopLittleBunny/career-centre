"""Generate the checked-in v1 schemas. Run only when intentionally revising contracts."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
S = {"type": "string", "minLength": 1}
ID = {"type": "string", "pattern": "^[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}$"}
HASH = {"type": "string", "pattern": "^sha256:[0-9a-f]{64}$"}
DATE = {"type": "string", "format": "date-time"}


def arr(item, minimum=0, unique=False):
    return {"type": "array", "items": item, "minItems": minimum, "uniqueItems": unique}


def obj(properties, optional=()):
    return {"type": "object", "additionalProperties": False,
            "required": [key for key in properties if key not in optional],
            "properties": properties}


def enum(*values):
    return {"enum": list(values)}


SPAN = obj({"start": {"type": "integer", "minimum": 0},
            "end": {"type": "integer", "minimum": 1}, "quote": S})
SOURCE_SPAN = obj({"source_id": ID, **SPAN["properties"]})
CLAIM = obj({
    "evidence_id": ID, "claim": S, "safe_wording": S, "source_type": S,
    "source_name": S, "source_excerpt": S, "confidence": enum("source_only", "user_confirmed", "externally_corroborated"),
    "restrictions": arr(S), "captured_at": S, "claim_fingerprint": HASH,
})
CANDIDATE = obj({
    "schema_version": {"const": "1.0"}, "source_schema_version": {"const": "4.0"},
    "passport_fingerprint": HASH, "name": S, "headline": {"type": "string"},
    "claims": arr(CLAIM), "corrections_fingerprint": HASH,
    "verification": {"const": "candidate_provided_not_independently_verified"},
})
CRITERION = obj({"criterion_id": ID, "name": S, "weight": {"type": "number", "minimum": 0.000001, "maximum": 1000000},
                 "anchors": obj({str(i): S for i in range(1, 6)})})
RUBRIC = obj({"rubric_id": ID, "version": ID, "competency_id": ID,
              "criteria": arr(CRITERION, 1), "weight_rationale": {"type": ["string", "null"]},
              "fingerprint": HASH})

PLAN = obj({
    "schema_version": {"const": "1.0"}, "plan_id": ID, "created_at": DATE,
    "title": S, "synthetic": {"type": "boolean"}, "candidate": CANDIDATE,
    "sources": arr(obj({"source_id": ID, "kind": enum("job_description", "company", "candidate"),
                        "name": S, "uri": {"type": ["string", "null"]}, "retrieved_at": DATE,
                        "text": S, "fingerprint": HASH}), 1),
    "requirements": arr(obj({"requirement_id": ID, "text": S, "essential": {"type": "boolean"},
                             "basis": enum("explicit", "inferred"), "inference_reason": {"type": ["string", "null"]},
                             "evidence_requirement": enum("direct_experience", "transfer_acceptable", "knowledge"),
                             "source_spans": arr(SOURCE_SPAN, 1)}), 1),
    "competencies": arr(obj({"competency_id": ID, "name": S, "definition": S,
                             "critical": {"type": "boolean"}, "requirement_ids": arr(ID, 1, True),
                             "weight": {"type": "number", "minimum": 0.000001, "maximum": 1000000},
                             "weight_rationale": {"type": ["string", "null"]}}), 1),
    "evidence_map": arr(obj({"requirement_id": ID,
                             "status": enum("direct", "adjacent", "gap", "unknown", "not_applicable"),
                             "evidence_ids": arr(ID, unique=True), "note": S}), 1),
    "rubrics": arr(RUBRIC, 1),
    "question_families": arr(obj({"family_id": ID, "competency_id": ID, "purpose": S}), 1),
    "questions": arr(obj({"question_id": ID, "family_id": ID, "text": S,
                          "type": enum("behavioral", "situational", "knowledge", "motivation"),
                          "modes": arr(enum("practice", "diagnostic", "assessment"), 1, True),
                          "rubric_id": ID, "rubric_version": ID}), 1),
    "prior_exposed_family_ids": arr(ID, unique=True),
    "readiness_policy": obj({
        "critical_min_families": {"type": "integer", "minimum": 2},
        "other_min_families": {"type": "integer", "minimum": 1},
        "minimum_coverage": {"type": "number", "minimum": 0.8, "maximum": 1},
        "target_rating": {"type": "number", "minimum": 3, "maximum": 5},
        "require_resolved_essential_evidence": {"const": True},
        "policy_status": {"const": "proposed_unvalidated_coaching_policy"},
    }),
    "modules": arr(obj({"module_id": ID, "title": S, "competency_ids": arr(ID, 1, True),
                        "learning_objective": S, "source_ids": arr(ID, unique=True)})),
}, optional=("modules",))

DELIVERY = obj({
    "basis": {"const": "supplied_audio_measurements"},
    "duration_seconds": {"type": "number", "exclusiveMinimum": 0},
    "word_count": {"type": "integer", "minimum": 0},
    "pause_count": {"type": "integer", "minimum": 0},
    "filler_count": {"type": "integer", "minimum": 0},
}, optional=("pause_count", "filler_count"))
PAYLOADS = {
    "run_started": obj({"run_id": ID, "mode": enum("practice", "diagnostic", "assessment")}),
    "question_presented": obj({"run_id": ID, "question_id": ID}),
    "attempt_submitted": obj({
        "attempt_id": ID, "presentation_event_id": ID, "transcript_revision_id": ID,
        "text": {"type": "string"}, "input_mode": enum("spoken", "written"),
        "assistance": enum("none", "coached", "unknown"),
        "capture_quality": enum("usable", "unusable"),
        "delivery": {"anyOf": [DELIVERY, {"type": "null"}]},
    }),
    "transcript_revised": obj({
        "attempt_id": ID, "transcript_revision_id": ID, "text": {"type": "string"},
        "reason": S, "kind": enum("capture_correction", "candidate_rewrite"),
        "capture_quality": enum("usable", "unusable"),
    }),
    "attempt_assistance_recorded": obj({
        "attempt_id": ID, "assistance": enum("coached", "unknown"), "reason": S,
    }),
    "rating_recorded": obj({
        "rating_id": ID, "attempt_id": ID, "transcript_revision_id": ID,
        "rubric_id": ID, "rubric_version": ID,
        "evaluator": obj({"kind": enum("host_model", "human"), "identifier": S, "version": S}),
        "status": enum("rated", "insufficient_evidence", "unusable_transcript"),
        "criteria": arr(obj({
            "criterion_id": ID, "rating": {"type": "integer", "minimum": 1, "maximum": 5},
            "rationale": S, "evidence_status": enum("demonstrated", "not_demonstrated"),
            "evidence_spans": arr(SPAN, 1),
        })),
        "feedback_claims": arr(obj({"evidence_id": ID, "wording": S})),
        "unsupported_claims": arr(obj({"span": SPAN, "reason": S})),
    }),
    "run_completed": obj({"run_id": ID}),
}
EVENT = {
    "oneOf": [obj({"event_id": ID, "at": DATE, "type": {"const": kind},
                    "payload": payload, "sequence": {"type": "integer", "minimum": 1},
                    "previous_hash": HASH, "event_hash": HASH})
              for kind, payload in PAYLOADS.items()]
}
SESSION = obj({"schema_version": {"const": "1.0"}, "session_id": ID, "plan_fingerprint": HASH,
               "created_at": DATE, "prior_exposed_family_ids": arr(ID, unique=True),
               "history_basis": enum("plan_only", "provided_prior_sessions"), "events": arr(EVENT)})

if __name__ == "__main__":
    for name, schema in (("plan", PLAN), ("session", SESSION)):
        schema = {"$schema": "https://json-schema.org/draft/2020-12/schema",
                  "$id": f"https://career-centre.local/interview-studio/{name}-v1.json",
                  "title": f"Interview Studio {name.title()} v1", **schema}
        (ROOT / "schemas" / f"{name}.schema.json").write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
