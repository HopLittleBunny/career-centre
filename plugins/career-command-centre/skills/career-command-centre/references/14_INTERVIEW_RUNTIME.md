# Interview runtime and portable records

Use this reference only when executable, schema-checked records are useful. Continue the conversation when the host cannot execute code; do not make runtime setup a condition for practice.

## What the core does

The bundled Python runtime validates imported Career Passport v4 evidence, role/source references, frozen rubrics and event transitions. It checks literal quotations against transcript offsets and computes ratings supplied by the host or a human. It does not read audio, fetch job postings, generate plans, judge answers, verify the truth of a CV, or prove that a quoted passage logically supports a judgement. Apply the evidence and rubric instructions before proposing an evaluation.

Use `scripts/interview_studio/core/cli.py`; schemas live in `scripts/interview_studio/schemas/`. Python 3.10+ and jsonschema 4.18–4.x are required. Check availability without a network call first. If execution is unavailable, save a labelled Markdown record rather than pretending to produce schema-compatible JSON.

## Prepare linked data

Read the actual plan/session schemas before creating JSON. Do not guess fields or enums. The v1 deterministic plan expects a strict Passport v4 evidence projection. If no valid Passport exists yet, use the portable coaching adapter in reference 15 or conversational interview records; do not invent job-search preferences or a Passport fingerprint to satisfy the runtime. No-CV preparation remains supported by the host workflow.

Keep the original Passport unchanged. The import command creates a detached projection; it does not migrate or overwrite the candidate's file. Register user-confirmed claims in the existing evidence ledger before a later import. A changed candidate snapshot or blueprint starts a new linked plan/session; keep older versions dated and preserve relevant family exposure history explicitly.

Commands, with actual paths substituted by the host:

```text
python scripts/interview_studio/core/cli.py import-passport Career_Passport.json --output Candidate_Projection.json
python scripts/interview_studio/core/cli.py validate --plan Interview_Plan.json --session Interview_Session.json --passport Career_Passport.json
python scripts/interview_studio/core/cli.py report --plan Interview_Plan.json --session Interview_Session.json --output Readiness_Report.json
```

Use the CLI's help for new-session and append-event arguments before writing. Never hand-edit integrity fields in a session; use `append_event` or the CLI to append event proposals. Use the Python `new_session` API with validated prior sessions when carrying history between sessions; a bare CLI new-session call cannot discover older files or account history on its own.

## Mandatory evidence distinctions

The runtime modes are `practice`, `diagnostic` and `assessment`. Every submitted attempt records assistance as `none`, `coached` or `unknown`. Only `none` can count for independent assessment. `attempt_assistance_recorded` can disclose help later and remove eligibility; it cannot restore an assisted attempt to independence. A candidate rewrite remains practice even after subsequent transcript corrections.

Keep machine transcription corrections distinct from rewriting the candidate's answer. A corrected transcript invalidates the old grade. Bind any new rating to the current transcript revision and rubric version. Audio observations, if supplied, need actual capture provenance and never affect the content index. Typed answers have no audio measurements.

The default proposed policy requires two unexposed families per critical competency, at least 80% weighted coverage, and a target of 3/5 in every assessed competency. The runtime permits stricter settings, not a weaker claim disguised as the same policy. A lighter session can still be useful and ends with incomplete coverage. All essential experience gaps remain visible even if hypothetical answers are excellent.

## Interpretation and limits

A hash chain checks internal consistency and append discipline through this API. It is not authentication or secure proctoring: an owner can edit exported files and recompute hashes. Family freshness is relative to supplied history, and meaningful independence between two family IDs requires authored semantic review. Do not call browser capture exports validated assessments or import their self-declared scores as trusted results.

A numeric rating still needs an actual, role-appropriate evaluator. A valid file proves structure and checked bindings, not the validity of the model's judgement. Treat a model's feedback as a provisional coaching judgement until calibrated against independent reviewers. Keep original source evidence, pending claims and improved examples distinct.
