"""Deterministic evidence and scoring contracts; this module never judges answers.

All judgement comes from a declared human or host-model evaluator. The core
checks structure, literal evidence bindings, record integrity and eligibility,
then computes transparent rubric indices. It cannot prove a claim is true or a
quoted passage logically supports an evaluator's interpretation.
"""
from __future__ import annotations

import copy
import hashlib
import json
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]


class ContractError(ValueError):
    """An input violates a schema, provenance rule or state transition."""


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ContractError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def load_json(path: str | Path) -> Any:
    def invalid_constant(value):
        raise ContractError(f"Non-finite JSON number: {value}")
    return json.loads(Path(path).read_text(encoding="utf-8"),
                      object_pairs_hook=_unique_object, parse_constant=invalid_constant)


def canonical_fingerprint(value: Any) -> str:
    """SHA-256 of sorted compact UTF-8 JSON (local v1 rule, not RFC 8785 JCS)."""
    try:
        encoded = json.dumps(value, sort_keys=True, separators=(",", ":"),
                             ensure_ascii=False, allow_nan=False).encode("utf-8")
    except (ValueError, TypeError, UnicodeError) as exc:
        raise ContractError(f"Cannot fingerprint non-canonical JSON: {exc}") from exc
    return "sha256:" + hashlib.sha256(encoded).hexdigest()


def _schema_errors(name: str, value: Any) -> list[str]:
    schema = load_json(ROOT / "schemas" / f"{name}.schema.json")
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    return [f"/{'/'.join(map(str, e.absolute_path))}: {e.message}"
            for e in sorted(validator.iter_errors(value), key=lambda e: str(list(e.path)))][:30]


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ContractError(message)


def _by_id(items: list[dict], key: str) -> dict:
    out = {}
    for item in items:
        value = item[key]
        _require(value not in out, f"Duplicate {key}: {value}")
        out[value] = item
    return out


def _dt(value: str) -> datetime:
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    _require(result.tzinfo is not None, "Timestamps must include timezone offsets")
    return result


def _span(text: str, span: dict, label: str) -> None:
    start, end = span["start"], span["end"]
    _require(0 <= start < end <= len(text), f"{label}: span offsets outside text")
    _require(text[start:end] == span["quote"], f"{label}: quote is not the actual substring at supplied offsets")
    _require(bool(span["quote"].strip()), f"{label}: evidence cannot be whitespace")


def import_passport(passport: dict) -> dict:
    """Validate Career Passport v4 and return a detached, minimal projection.

    The exact upstream v4 schema is vendored under schemas; no migration, source
    edit or evidence upgrading happens here. Original source-document hashes,
    where present, remain the passport author's claims rather than verification.
    """
    errors = _schema_errors("career_passport_v4", passport)
    if errors:
        raise ContractError("Invalid Career Passport v4: " + "; ".join(errors))
    _by_id(passport["evidence"], "evidence_id")
    _by_id(passport.get("source_documents", []), "source_id")
    known_names = {s["name"] for s in passport.get("source_documents", [])}
    claims = []
    keys = ("evidence_id", "claim", "safe_wording", "source_type", "source_name",
            "source_excerpt", "confidence", "restrictions", "captured_at")
    for evidence in passport["evidence"]:
        _require(all(evidence[key].strip() for key in
                     ("claim", "safe_wording", "source_name", "source_excerpt", "captured_at")),
                 f"Evidence {evidence['evidence_id']} needs nonblank provenance")
        if evidence["source_type"] in {"current_cv", "historical_cv", "uploaded_evidence"}:
            _require(evidence["source_name"] in known_names,
                     f"Evidence {evidence['evidence_id']} source is not registered in source_documents")
        claim = {key: copy.deepcopy(evidence[key]) for key in keys}
        claim["claim_fingerprint"] = canonical_fingerprint(claim)
        claims.append(claim)
    return {
        "schema_version": "1.0", "source_schema_version": "4.0",
        "passport_fingerprint": canonical_fingerprint(passport),
        "name": passport["profile"]["name"], "headline": passport["profile"]["headline"],
        "claims": claims, "corrections_fingerprint": canonical_fingerprint(passport["corrections"]),
        "verification": "candidate_provided_not_independently_verified",
    }


def _plan_indexes(plan: dict) -> dict:
    return {
        "sources": _by_id(plan["sources"], "source_id"),
        "requirements": _by_id(plan["requirements"], "requirement_id"),
        "competencies": _by_id(plan["competencies"], "competency_id"),
        "claims": _by_id(plan["candidate"]["claims"], "evidence_id"),
        "families": _by_id(plan["question_families"], "family_id"),
        "questions": _by_id(plan["questions"], "question_id"),
        "rubrics": {(r["rubric_id"], r["version"]): r for r in plan["rubrics"]},
    }


def _validate_plan_links(plan: dict) -> None:
    ix = _plan_indexes(plan)
    _require(len(ix["rubrics"]) == len(plan["rubrics"]), "Duplicate rubric ID/version")
    for claim in ix["claims"].values():
        digest = canonical_fingerprint({k: v for k, v in claim.items() if k != "claim_fingerprint"})
        _require(claim["claim_fingerprint"] == digest, f"Claim fingerprint mismatch: {claim['evidence_id']}")
    for source in ix["sources"].values():
        _require(source["fingerprint"] == canonical_fingerprint(source["text"]),
                 f"Source fingerprint mismatch: {source['source_id']}")
    mapped_requirements = set()
    for requirement in ix["requirements"].values():
        if requirement["basis"] == "inferred":
            _require(bool((requirement["inference_reason"] or "").strip()), "Inferred requirements need their rationale")
        for span in requirement["source_spans"]:
            _require(span["source_id"] in ix["sources"], "Requirement references an unknown source")
            source = ix["sources"][span["source_id"]]
            _require(source["kind"] != "candidate", "Candidate evidence cannot establish a role requirement")
            _span(source["text"], span, requirement["requirement_id"])
    weights = {c["weight"] for c in ix["competencies"].values()}
    for competency in ix["competencies"].values():
        _require(set(competency["requirement_ids"]) <= ix["requirements"].keys(), "Unknown competency requirement link")
        mapped_requirements.update(competency["requirement_ids"])
        if len(weights) > 1:
            _require(bool((competency["weight_rationale"] or "").strip()), "Unequal competency weights require explicit rationales")
    _require(mapped_requirements == ix["requirements"].keys(), "Every requirement must map to a competency")
    evidence_maps = _by_id(plan["evidence_map"], "requirement_id")
    _require(evidence_maps.keys() == ix["requirements"].keys(), "Evidence map must cover every requirement exactly once")
    for entry in evidence_maps.values():
        _require(set(entry["evidence_ids"]) <= ix["claims"].keys(), "Evidence map references an unknown candidate claim")
        if entry["status"] in {"direct", "adjacent"}:
            _require(bool(entry["evidence_ids"]), "Direct/adjacent evidence requires candidate evidence IDs")
        else:
            _require(not entry["evidence_ids"], "Gap/unknown/not-applicable entries cannot claim matched evidence")
        if entry["status"] == "not_applicable":
            _require(not ix["requirements"][entry["requirement_id"]]["essential"], "An essential requirement cannot be not_applicable")
    for rubric in ix["rubrics"].values():
        _require(rubric["competency_id"] in ix["competencies"], "Rubric references an unknown competency")
        _by_id(rubric["criteria"], "criterion_id")
        if len({c["weight"] for c in rubric["criteria"]}) > 1:
            _require(bool((rubric["weight_rationale"] or "").strip()), "Unequal criterion weights require a rationale")
        expected = canonical_fingerprint({k: v for k, v in rubric.items() if k != "fingerprint"})
        _require(rubric["fingerprint"] == expected, "Rubric fingerprint mismatch")
    for family in ix["families"].values():
        _require(family["competency_id"] in ix["competencies"], "Question family references unknown competency")
    for question in ix["questions"].values():
        _require(question["family_id"] in ix["families"], "Question references unknown family")
        key = (question["rubric_id"], question["rubric_version"])
        _require(key in ix["rubrics"], "Question references unknown rubric version")
        _require(ix["rubrics"][key]["competency_id"] == ix["families"][question["family_id"]]["competency_id"],
                 "Question family and rubric competencies differ")
    for module in plan.get("modules", []):
        _require(set(module["competency_ids"]) <= ix["competencies"].keys(), "Module references unknown competency")
        _require(set(module["source_ids"]) <= ix["sources"].keys(), "Module references unknown source")
    if plan.get("modules"):
        _by_id(plan["modules"], "module_id")
    # Exposures may refer to old plan families that are not in the current plan.
    for competency in ix["competencies"].values():
        eligible = {q["family_id"] for q in ix["questions"].values()
                    if "assessment" in q["modes"] and
                    ix["families"][q["family_id"]]["competency_id"] == competency["competency_id"]}
        minimum = plan["readiness_policy"]["critical_min_families" if competency["critical"] else "other_min_families"]
        _require(len(eligible) >= minimum, f"Insufficient assessment question families for {competency['competency_id']}")


def validate_plan(plan: dict) -> list[str]:
    errors = _schema_errors("plan", plan)
    if errors:
        return errors
    try:
        canonical_fingerprint(plan)
        _validate_plan_links(plan)
    except (ContractError, ValueError, TypeError, KeyError) as exc:
        errors.append(str(exc))
    return errors


def _validated_plan(plan: dict) -> None:
    errors = validate_plan(plan)
    if errors:
        raise ContractError("Invalid plan: " + "; ".join(errors))


def _genesis(session: dict) -> str:
    return canonical_fingerprint({key: value for key, value in session.items() if key != "events"})


def new_session(plan: dict, session_id: str, created_at: str,
                prior_sessions: Iterable[tuple[dict, dict]] = ()) -> dict:
    """Create a detached session, optionally carrying validated prior exposures.

    The caller must supply relevant history. There is no account lookup or hidden
    memory. Historical family IDs must be stable across plans to retain meaning.
    """
    _validated_plan(plan)
    exposures = set(plan["prior_exposed_family_ids"])
    supplied = False
    for old_plan, old_session in prior_sessions:
        errors = validate_session(old_plan, old_session)
        _require(not errors, "Invalid prior session: " + "; ".join(errors))
        _require(old_plan["candidate"]["passport_fingerprint"] == plan["candidate"]["passport_fingerprint"],
                 "Prior session belongs to a different candidate snapshot; explicitly reconcile evidence first")
        old_rubrics = {(r["rubric_id"], r["version"]): r for r in old_plan["rubrics"]}
        for rubric in plan["rubrics"]:
            previous = old_rubrics.get((rubric["rubric_id"], rubric["version"]))
            _require(previous is None or previous["fingerprint"] == rubric["fingerprint"],
                     "A reused rubric version has different content; increment its version")
        state = _replay(old_plan, old_session)
        last_time = old_session["events"][-1]["at"] if old_session["events"] else old_session["created_at"]
        _require(_dt(created_at) >= _dt(last_time), "New session cannot precede its supplied history")
        exposures.update(state["exposed"])
        supplied = True
    session = {
        "schema_version": "1.0", "session_id": session_id,
        "plan_fingerprint": canonical_fingerprint(plan), "created_at": created_at,
        "prior_exposed_family_ids": sorted(exposures),
        "history_basis": "provided_prior_sessions" if supplied else "plan_only", "events": [],
    }
    errors = validate_session(plan, session)
    _require(not errors, "Invalid new session: " + "; ".join(errors))
    return session


def _validate_rating(plan: dict, ix: dict, attempt: dict, rating: dict) -> None:
    question = ix["questions"][attempt["question_id"]]
    key = (rating["rubric_id"], rating["rubric_version"])
    _require(key == (question["rubric_id"], question["rubric_version"]), "Rating changed the frozen rubric version")
    _require(rating["transcript_revision_id"] == attempt["revision_id"], "Rating must bind to the current transcript revision")
    expected = _by_id(ix["rubrics"][key]["criteria"], "criterion_id")
    actual = _by_id(rating["criteria"], "criterion_id")
    _require(actual.keys() <= expected.keys(), "Unknown rating criterion")
    for item in actual.values():
        for span in item["evidence_spans"]:
            _span(attempt["text"], span, item["criterion_id"])
        _require(item["evidence_status"] != "not_demonstrated" or item["rating"] == 1,
                 "Not-demonstrated criteria cannot earn a positive proficiency rating")
    for item in rating["unsupported_claims"]:
        _span(attempt["text"], item["span"], "Unsupported claim")
    for claim in rating["feedback_claims"]:
        _require(claim["evidence_id"] in ix["claims"], "Feedback references an unknown candidate claim")
        approved = ix["claims"][claim["evidence_id"]]
        _require(claim["wording"] == approved["safe_wording"], "Feedback claim expands or changes approved candidate wording")
    if rating["status"] == "rated":
        _require(actual.keys() == expected.keys(), "A rated answer needs every required criterion exactly once")
        _require(attempt["capture_quality"] == "usable" and bool(attempt["text"].strip()),
                 "Unusable or empty transcripts cannot receive content scores")
        _require(not rating["unsupported_claims"], "Unsupported claims require clarification before a rated result")
    else:
        _require(not rating["criteria"], "Unscored feedback must not contain numeric ratings")
        if rating["status"] == "unusable_transcript":
            _require(attempt["capture_quality"] == "unusable", "Unusable status conflicts with transcript quality")


def _replay(plan: dict, session: dict) -> dict:
    ix = _plan_indexes(plan)
    state = {"runs": {}, "run_order": [], "active_run": None, "presentations": {},
             "attempts": {}, "event_ids": set(), "revision_ids": set(), "rating_ids": set(),
             "exposed": set(session["prior_exposed_family_ids"])}
    _require(set(plan["prior_exposed_family_ids"]) <= state["exposed"], "Session dropped plan exposure history")
    previous = _genesis(session)
    previous_time = _dt(session["created_at"])
    for sequence, event in enumerate(session["events"], 1):
        _require(event["sequence"] == sequence, "Event sequence is not append-only")
        _require(event["event_id"] not in state["event_ids"], "Duplicate event ID")
        _require(event["previous_hash"] == previous, "Event previous_hash is broken")
        expected_hash = canonical_fingerprint({k: v for k, v in event.items() if k != "event_hash"})
        _require(event["event_hash"] == expected_hash, "Event hash mismatch: history was modified")
        when = _dt(event["at"])
        _require(when >= previous_time, "Events cannot move backwards in time")
        state["event_ids"].add(event["event_id"])
        previous, previous_time = event["event_hash"], when
        payload, kind = event["payload"], event["type"]
        if kind == "run_started":
            _require(state["active_run"] is None, "Complete the active run before starting another")
            _require(payload["run_id"] not in state["runs"], "Duplicate run ID")
            state["runs"][payload["run_id"]] = {**payload, "complete": False, "started_at": event["at"], "attempt_ids": []}
            state["run_order"].append(payload["run_id"])
            state["active_run"] = payload["run_id"]
        elif kind == "question_presented":
            _require(payload["run_id"] == state["active_run"], "Question must belong to the active run")
            _require(payload["question_id"] in ix["questions"], "Unknown question")
            question = ix["questions"][payload["question_id"]]
            run = state["runs"][payload["run_id"]]
            _require(run["mode"] in question["modes"], "Question is unavailable in this mode")
            if run["mode"] == "assessment":
                _require(question["family_id"] not in state["exposed"], "Assessment family was already exposed; choose an unseen family")
            state["presentations"][event["event_id"]] = {**payload, "family_id": question["family_id"], "attempt_id": None}
            state["exposed"].add(question["family_id"])
        elif kind == "attempt_submitted":
            _require(payload["attempt_id"] not in state["attempts"], "Attempt IDs are immutable and unique")
            _require(payload["presentation_event_id"] in state["presentations"], "Attempt has no presented question")
            presentation = state["presentations"][payload["presentation_event_id"]]
            _require(presentation["run_id"] == state["active_run"], "Cannot submit an attempt to an inactive run")
            _require(presentation["attempt_id"] is None, "An answer is already attached; append a transcript revision or present a new practice attempt")
            _require(payload["transcript_revision_id"] not in state["revision_ids"], "Transcript revision IDs must be unique")
            _require(payload["input_mode"] == "spoken" or payload["delivery"] is None, "Written answers cannot carry measured audio delivery")
            state["revision_ids"].add(payload["transcript_revision_id"])
            presentation["attempt_id"] = payload["attempt_id"]
            attempt = {**payload, "run_id": presentation["run_id"], "question_id": presentation["question_id"],
                       "family_id": presentation["family_id"], "revision_id": payload["transcript_revision_id"],
                       "candidate_rewritten": False, "latest_rating": None}
            state["attempts"][payload["attempt_id"]] = attempt
            state["runs"][presentation["run_id"]]["attempt_ids"].append(payload["attempt_id"])
        elif kind == "transcript_revised":
            _require(payload["attempt_id"] in state["attempts"], "Unknown attempt for transcript revision")
            _require(payload["transcript_revision_id"] not in state["revision_ids"], "Transcript revision IDs must be unique")
            attempt = state["attempts"][payload["attempt_id"]]
            attempt.update({"revision_id": payload["transcript_revision_id"], "text": payload["text"],
                            "capture_quality": payload["capture_quality"], "latest_rating": None})
            attempt["candidate_rewritten"] = attempt["candidate_rewritten"] or payload["kind"] == "candidate_rewrite"
            state["revision_ids"].add(payload["transcript_revision_id"])
        elif kind == "attempt_assistance_recorded":
            _require(payload["attempt_id"] in state["attempts"], "Unknown attempt for assistance disclosure")
            attempt = state["attempts"][payload["attempt_id"]]
            rank = {"none": 0, "unknown": 1, "coached": 2}
            _require(rank[payload["assistance"]] >= rank[attempt["assistance"]],
                     "Assistance disclosures are monotonic; coached status cannot be downgraded")
            attempt["assistance"] = payload["assistance"]
        elif kind == "rating_recorded":
            _require(payload["attempt_id"] in state["attempts"], "Unknown attempt for rating")
            _require(payload["rating_id"] not in state["rating_ids"], "Rating IDs are immutable and unique")
            attempt = state["attempts"][payload["attempt_id"]]
            _validate_rating(plan, ix, attempt, payload)
            attempt["latest_rating"] = payload
            state["rating_ids"].add(payload["rating_id"])
        elif kind == "run_completed":
            _require(payload["run_id"] == state["active_run"], "Can only complete the active run")
            state["runs"][payload["run_id"]]["complete"] = True
            state["active_run"] = None
    return state


def validate_session(plan: dict, session: dict) -> list[str]:
    errors = validate_plan(plan)
    if errors:
        return ["Plan: " + error for error in errors]
    errors = _schema_errors("session", session)
    if errors:
        return errors
    try:
        _require(session["plan_fingerprint"] == canonical_fingerprint(plan), "Plan fingerprint mismatch; create a new session for a changed plan or rubric")
        _require(_dt(session["created_at"]) >= _dt(plan["created_at"]), "Session cannot precede its frozen plan")
        _replay(plan, session)
    except (ContractError, ValueError, TypeError, KeyError) as exc:
        errors.append(str(exc))
    return errors


def append_event(plan: dict, session: dict, event: dict) -> dict:
    """Validate and append to a COPY; input objects and past records stay unchanged."""
    errors = validate_session(plan, session)
    _require(not errors, "Invalid session: " + "; ".join(errors))
    _require(set(event) == {"event_id", "at", "type", "payload"}, "Supply only event_id, at, type and payload; integrity fields are generated")
    result = copy.deepcopy(session)
    appended = copy.deepcopy(event)
    appended["sequence"] = len(result["events"]) + 1
    appended["previous_hash"] = result["events"][-1]["event_hash"] if result["events"] else _genesis(result)
    appended["event_hash"] = canonical_fingerprint(appended)
    result["events"].append(appended)
    errors = validate_session(plan, result)
    _require(not errors, "Event rejected: " + "; ".join(errors))
    return result


def _rating_value(ix: dict, rating: dict) -> float | None:
    if not rating or rating["status"] != "rated":
        return None
    rubric = ix["rubrics"][(rating["rubric_id"], rating["rubric_version"])]
    scores = {criterion["criterion_id"]: criterion["rating"] for criterion in rating["criteria"]}
    return sum(scores[c["criterion_id"]] * c["weight"] for c in rubric["criteria"]) / sum(c["weight"] for c in rubric["criteria"])


def report(plan: dict, session: dict) -> dict:
    """Compute a bounded coaching report from the latest STARTED assessment run."""
    errors = validate_session(plan, session)
    _require(not errors, "Cannot report invalid data: " + "; ".join(errors))
    ix, state = _plan_indexes(plan), _replay(plan, session)
    assessments = [state["runs"][key] for key in state["run_order"] if state["runs"][key]["mode"] == "assessment"]
    run = assessments[-1] if assessments else None
    policy = plan["readiness_policy"]
    rows, attempt_rows, raw_ratings = [], [], {}
    for attempt in state["attempts"].values():
        rating = attempt["latest_rating"]
        value = _rating_value(ix, rating)
        mode = state["runs"][attempt["run_id"]]["mode"]
        exclusions = []
        if mode != "assessment":
            exclusions.append("practice_or_diagnostic")
        elif not run or attempt["run_id"] != run["run_id"]:
            exclusions.append("not_latest_assessment")
        if attempt["assistance"] != "none":
            exclusions.append("coached" if attempt["assistance"] == "coached" else "assistance_unknown")
        if attempt["candidate_rewritten"]:
            exclusions.append("candidate_rewrite")
        if value is None:
            exclusions.append("no_current_valid_rating")
        delivery = copy.deepcopy(attempt["delivery"])
        if delivery:
            delivery["words_per_minute"] = round(delivery["word_count"] / delivery["duration_seconds"] * 60, 1)
        attempt_rows.append({"attempt_id": attempt["attempt_id"], "run_id": attempt["run_id"], "mode": mode,
                             "question_id": attempt["question_id"], "transcript_revision_id": attempt["revision_id"],
                             "rating_status": rating["status"] if rating else "not_rated",
                             "content_rating": round(value, 3) if value is not None else None,
                             "content_index": round(25 * (value - 1), 1) if value is not None else None,
                             "assistance": attempt["assistance"],
                             "eligible_for_current_assessment": not exclusions,
                             "assessment_exclusion_reasons": exclusions,
                             "delivery_observations": delivery})
    total_weight = sum(c["weight"] for c in ix["competencies"].values())
    for competency in ix["competencies"].values():
        values = {}
        if run:
            for attempt_id in run["attempt_ids"]:
                attempt = state["attempts"][attempt_id]
                family = ix["families"][attempt["family_id"]]
                if (family["competency_id"] != competency["competency_id"] or
                        attempt["candidate_rewritten"] or attempt["assistance"] != "none"):
                    continue
                value = _rating_value(ix, attempt["latest_rating"])
                if value is not None:
                    values[attempt["family_id"]] = value
        minimum = policy["critical_min_families" if competency["critical"] else "other_min_families"]
        avg = sum(values.values()) / len(values) if values else None
        raw_ratings[competency["competency_id"]] = avg
        rows.append({"competency_id": competency["competency_id"], "name": competency["name"],
                     "critical": competency["critical"], "weight": competency["weight"],
                     "rated_distinct_families": len(values), "required_families": minimum,
                     "coverage_status": "sufficient" if len(values) >= minimum else "partial" if values else "not_assessed",
                     "content_rating": round(avg, 3) if avg is not None else None,
                     "content_index": round(25 * (avg - 1), 1) if avg is not None else None})
    covered_weight = sum(row["weight"] for row in rows if row["coverage_status"] == "sufficient")
    coverage = covered_weight / total_weight
    observed = [row for row in rows if row["content_rating"] is not None]
    observed_rating = (sum(row["weight"] * raw_ratings[row["competency_id"]] for row in observed) /
                       sum(row["weight"] for row in observed)) if observed else None
    critical_missing = [row["competency_id"] for row in rows if row["critical"] and row["coverage_status"] != "sufficient"]
    below_target = [row["competency_id"] for row in observed if raw_ratings[row["competency_id"]] < policy["target_rating"]]
    gaps = []
    for mapping in plan["evidence_map"]:
        requirement = ix["requirements"][mapping["requirement_id"]]
        unresolved = mapping["status"] in {"gap", "unknown"} or (requirement["evidence_requirement"] == "direct_experience" and mapping["status"] == "adjacent")
        if unresolved:
            gaps.append({"requirement_id": mapping["requirement_id"], "status": mapping["status"],
                         "essential": requirement["essential"], "note": mapping["note"]})
    blockers = []
    if not run:
        status = "no_assessment"
        blockers.append("No independent assessment has been started.")
    elif not run["complete"]:
        status = "assessment_in_progress"
        blockers.append("The latest assessment run is incomplete; earlier results are not substituted.")
    elif critical_missing or coverage < policy["minimum_coverage"]:
        status = "incomplete_assessment"
    elif any(gap["essential"] for gap in gaps):
        status = "essential_evidence_unresolved"
    elif below_target:
        status = "practice_needed"
    else:
        status = "provisional_target_met"
    if critical_missing:
        blockers.append("Critical competencies need more independent question families: " + ", ".join(critical_missing))
    if coverage < policy["minimum_coverage"]:
        blockers.append("Weighted assessment coverage is below the configured practice policy.")
    if any(gap["essential"] for gap in gaps):
        blockers.append("Essential role evidence remains a gap or unknown; fluent answers do not resolve it.")
    if below_target:
        blockers.append("Competencies below the configured practice target: " + ", ".join(below_target))
    return {
        "schema_version": "1.0", "plan_id": plan["plan_id"], "session_id": session["session_id"],
        "status": status, "latest_assessment_run_id": run["run_id"] if run else None,
        "weighted_coverage": round(coverage, 4),
        "observed_content_index": round(25 * (observed_rating - 1), 1) if observed_rating is not None else None,
        "competencies": rows, "attempts": attempt_rows, "evidence_gaps": gaps, "blockers": blockers,
        "score_meaning": "Coaching index for observed answers, not probability of hiring or verified capability.",
        "policy_status": policy["policy_status"],
        "exposure_scope": "Only the plan and supplied session history; external prior practice cannot be detected.",
        "integrity_scope": "Hash chain detects mismatches and API appends preserve prior records; it is not authenticated against someone rebuilding the chain.",
        "evidence_scope": "Literal source/transcript binding checks provenance pointers, not truth or whether an interpretation follows from a quote.",
        "family_scope": "Distinctness is checked by supplied family IDs; authors must review semantic overlap and exposure classification.",
        "last_event_hash": session["events"][-1]["event_hash"] if session["events"] else _genesis(session),
    }
