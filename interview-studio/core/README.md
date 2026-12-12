# Interview Studio core — contract v1.0

This is a working deterministic core for Career Centre's interview preparation workflow. It imports a Career Passport, validates an authored interview plan, records attempts and transcript revisions, checks externally supplied evaluations, and computes a bounded coaching report.

**It does not read job URLs/PDFs, generate questions, transcribe speech, judge an answer, fetch company facts, or call a model.** Those tasks belong to the host conversation and its available tools. The scorer accepts an explicitly identified human or host-model judgement; there is no keyword-based or pretend AI scoring fallback.

## Run

Python 3.10+ and `jsonschema>=4.18,<5` are required. The development environment used jsonschema 4.26.0.

From the repository root:

```bash
python interview-studio/core/cli.py validate \
  --plan interview-studio/fixtures/synthetic_plan.json \
  --session interview-studio/fixtures/synthetic_session.json \
  --passport interview-studio/fixtures/synthetic_passport_v4.json

python interview-studio/core/cli.py report \
  --plan interview-studio/fixtures/synthetic_plan.json \
  --session interview-studio/fixtures/synthetic_session.json

python -m unittest discover -s interview-studio/tests -v
```

The fixture is fictional. Its ratings are hand-supplied test inputs, not evidence of model accuracy or a real person's readiness. A 3/5 supplied rating maps to a 50/100 index because the index is `25 × (rating − 1)`; this is an explicit display scale, not a pass percentage.

## Portable installation inside Career Centre

Copy these directories without changing their relative layout:

```text
<skill>/scripts/interview_studio/core/__init__.py
<skill>/scripts/interview_studio/core/engine.py
<skill>/scripts/interview_studio/core/cli.py
<skill>/scripts/interview_studio/core/requirements.txt
<skill>/scripts/interview_studio/schemas/plan.schema.json
<skill>/scripts/interview_studio/schemas/session.schema.json
<skill>/scripts/interview_studio/schemas/career_passport_v4.schema.json
```

Run `<skill>/scripts/interview_studio/core/cli.py` with the same arguments. The runtime looks for sibling `schemas/`; it has no repository checkout dependency. The passport schema is an exact copy of the upstream Career Centre v4 schema. No input passport is edited or migrated.

If Python or jsonschema is unavailable, the host must say that mechanical validation was unavailable. It must not claim the core ran successfully. The host can still conduct practice and provide qualitative coaching.

## Public API

| Function | Contract |
| --- | --- |
| `load_json(path)` | Load JSON; reject duplicate object keys and NaN/Infinity. |
| `canonical_fingerprint(value)` | Hash deterministic sorted compact UTF-8 JSON. |
| `import_passport(passport)` | Validate strict v4, enforce nonblank evidence provenance and registered CV sources, return a detached minimal candidate projection. |
| `validate_plan(plan)` | Return error strings; empty means structural/link validation passed. |
| `new_session(plan, session_id, created_at, prior_sessions=())` | Create an empty frozen-plan session. Optional history is iterable `(old_plan, old_session)` pairs. |
| `append_event(plan, session, event)` | Return a new session after validation; do not mutate the input. |
| `validate_session(plan, session)` | Check schemas, plan binding, hash chain, chronology and transitions. |
| `report(plan, session)` | Return answer indices, coverage, gaps, blockers and latest assessment status. |

Invalid mutations raise `ContractError`. `validate_*` returns errors rather than raising for expected invalid records. The CLI returns exit code 1 for invalid data, 0 for valid data. `--output` exclusively creates a new file; it will not overwrite a retained record.

The CLI also exposes `import-passport`, `new-session` and `append-event`. Use `--help` for their arguments. The Python API is required when creating a new session with supplied prior-session history.

## Plan structure

The checked-in `plan.schema.json` is the precise contract. A v1 plan includes:

- Plan ID, creation time, title, and explicit synthetic-data flag.
- Candidate projection with a fingerprint of the complete source passport and fingerprinted source-backed claims. Contact details and unrelated search preferences are not copied into that projection.
- Source records with actual text, optional URI, retrieval time and fingerprint. This preserves extracted content; it does not attest to an original PDF's bytes or a URL's current contents.
- Explicit or inferred requirements, with exact source spans and inference rationale when relevant.
- Competencies, requirement links, criticality and weights.
- Exactly one evidence-map entry per requirement: direct, adjacent, gap, unknown or not applicable. Essential requirements cannot be marked not applicable.
- Versioned rubrics with named criteria and five behavioral anchors per criterion.
- Question families linked to a competency, and question variants linked to a family and frozen rubric version.
- Recorded prior exposed family IDs.
- An explicit proposed readiness policy.
- Optional learning modules.

Every source-span reference uses the literal source text and Python Unicode-code-point offsets `[start, end)`. Transcript spans follow the same rule. JavaScript clients must convert UTF-16 positions to code-point positions when text contains non-BMP characters. A quote elsewhere in the text does not satisfy an incorrect offset.

All properties are closed by the JSON schemas. Additional fields require a deliberate contract revision. Source text is treated as data; this core never interprets it as executable instructions.

### Fingerprinting

`canonical_fingerprint` uses Python JSON with sorted keys, compact separators, UTF-8, unescaped non-ASCII characters, and no nonfinite numbers. This is the project's **sorted-json-utf8-v1** rule, not an implementation of RFC 8785/JCS. Numeric representation matters: `1` and `1.0` are different serialized inputs. Hosts should use this helper rather than attempting cross-language approximations.

Source fingerprints cover the source's `text` string. Claim fingerprints cover all fields of the imported claim except its own digest. Rubric fingerprints cover the full rubric except its own digest. The session binds to the complete plan fingerprint.

## Append-only event model

The host supplies exactly `event_id`, `at`, `type` and `payload`. The core adds sequence and chain hashes. Dates must include a timezone and cannot move backwards. An active run must be completed before another starts.

| Event | Main behavior |
| --- | --- |
| `run_started` | Start practice, diagnostic or assessment with a unique run ID. |
| `question_presented` | Link a known question to the active run; record family exposure immediately. |
| `attempt_submitted` | Append one answer with original transcript, capture quality and declared assistance: none, coached or unknown. |
| `transcript_revised` | Append capture correction or candidate rewrite; previous rating becomes stale. |
| `attempt_assistance_recorded` | Record later-disclosed coaching or uncertainty; it can only disqualify, not restore independent eligibility. |
| `rating_recorded` | Append a declared evaluator's structured judgement for the current transcript and frozen rubric. |
| `run_completed` | Close the active run. Closing does not imply adequate coverage or success. |

An answer cannot overwrite a previous answer. A capture correction may be regraded, including after a run closes. A candidate rewrite permanently excludes that attempt from independent assessment, even if a later revision is called a capture correction. The host must classify revisions honestly; the core cannot determine whether edited text was coached.

Every answer must explicitly declare `assistance: none|coached|unknown`. Hints, model answers, relevant external help or coached scaffolding make an answer `coached`; missing knowledge about assistance is `unknown`. Only `none` qualifies for independent assessment. Later disclosures can move `none → unknown → coached`, or directly `none → coached`; they cannot move back. The content rating remains available as coaching feedback, but its readiness contribution is excluded rather than assigned zero. Reports include the current assistance state and `assessment_exclusion_reasons`. Self-reported `none` is not a trusted proctoring claim.

In a production host, retain the prior log/head, serialize concurrent writes and carry history deliberately. This filesystem API is not a transactional multiuser persistence service.

## Evaluator contract

A rating names its evaluator (`human` or `host_model`, identifier and version), attempt, current transcript revision, rubric ID and rubric version. A `rated` result must include every rubric criterion exactly once. Each criterion has an integer 1–5 rating, rationale and at least one exact transcript span. A criterion marked `not_demonstrated` can only receive level 1.

`insufficient_evidence` and `unusable_transcript` results have no numeric criterion ratings. Empty or unusable transcripts cannot be scored. Criteria missing from a rated result are a validation failure, not zeros to average.

Feedback's structured candidate-claim assertions must reference a known evidence ID and use its exact approved `safe_wording`. This prevents that structured field from upgrading “coordinated” to “owned” or inventing a metric. New information requires a reviewed source/evidence update and new plan; the core does not silently promote an interview assertion into verified career history.

If the evaluator identifies unresolved unsupported assertions in the response, it supplies literal spans under `unsupported_claims`. The result remains unscored until clarified. The core cannot itself discover every unsupported factual assertion or validate a free-text rationale's semantics.

### Limits of the guarantees

- **Hash integrity:** The chain detects a mismatch or corruption relative to its recorded links. Library mutations append rather than rewrite. An owner who reconstructs the entire chain can forge a different history; there is no cryptographic signature, trusted timestamp, proctoring or client attestation.
- **Evidence binding:** Exact quotation proves that supplied text occurs at the referenced position. It does not establish factual truth, independent verification, or that the evaluator's interpretation logically follows from the text.
- **Unseen questions:** “Unseen” means no exposure is recorded in the supplied plan/session history. There is no access to the candidate's practice outside that history.
- **Question independence:** The core compares supplied family IDs. Authors must review whether supposedly different families are actually paraphrases or semantically overlapping.
- **Judgement quality:** The runtime performs no AI inference and cannot establish scorer validity. Human calibration and adversarial evaluation remain necessary.

## Scoring and readiness

Criterion scores are weighted within their frozen rubric. Defaults are equal; unequal criterion weights require a rationale. Each competency averages distinct qualifying families. Competencies receive equal default weights, regardless of how many questions were asked; unequal competency weights require documented rationales. Weights are finite positive values between 0.000001 and 1,000,000.

The visible index is `25 × (weighted mean rating − 1)`. It is a coaching display scale. Missing evidence yields `null`, not zero. An actual level-1 evaluated answer maps to zero on that display scale, which is different from no observation.

Readiness uses only the **latest started assessment run**. A new incomplete or failed assessment cannot fall back to an old successful one. Practice and diagnostic scores stay visible in the attempt history but never supply readiness coverage. A previously presented family cannot be presented again in assessment, including after practice or diagnostic exposure in supplied history.

The sample policy requires:

- At least two distinct independent families per critical competency.
- At least one per other competency.
- All critical competencies sufficiently covered.
- At least 80% weighted competency coverage overall.
- No essential evidence gap, unknown, or merely adjacent evidence where direct experience is required.
- A mean rating of at least 3/5 in each observed competency.
- Completion of the latest assessment run.

These are **proposed, unvalidated product policies**, not established hiring thresholds. The plan carries the policy and can make it stricter. Essential-evidence resolution and the minimum two critical families cannot be disabled by the schema.

The report returns `no_assessment`, `assessment_in_progress`, `incomplete_assessment`, `essential_evidence_unresolved`, `practice_needed` or `provisional_target_met`. Always display coverage, unresolved gaps and the report's scope statements with the observed index. Do not turn the index into a hiring probability, universal readiness certification or verified skill level.

Optional audio measurements are supplied separately and can yield descriptive words per minute. They never affect content indices. Written answers cannot include audio measurements. No emotion, personality, honesty, accent-quality or inferred confidence field exists in this contract.

## Verification

`tests/test_core.py` exercises the consequential boundaries: strict passport import, provenance, fingerprints, literal spans, invalid numerics, full criterion coverage, unsupported claims, immutable attempts, transcript revisions, score invalidation, exposure history, stale rubric versions, latest-run isolation, essential evidence gaps, distinct-family coverage, and content/delivery separation.

These tests verify deterministic contract behavior. They do not validate an interview judgement model, user outcomes, fairness across populations, microphone/browser support or end-to-end host capabilities.
