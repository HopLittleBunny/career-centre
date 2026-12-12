# Interview Studio implementation status

Status date: 12 December 2026, Australia/Melbourne.

This is a functional preparation foundation inside Career Centre, with a deterministic validation core and a separate browser capture companion. It is not yet an automatically connected voice interview service. The observations below describe implementation and checks recorded during the build; they do not establish calibrated scoring, real-user learning outcomes or production deployment.

## Implemented layers

| Area | Implemented | Current limit |
| --- | --- | --- |
| Host routing | Interview intent takes precedence over ordinary job-search setup in the personal Career Centre skill and both provider source skills | The host must actually load the updated skill; a cached surface is not evidence of current behavior |
| Role preparation | Instructions for sourced role understanding, requirement/evidence mapping, company research and adaptive modules | Real extraction, research and plan quality depend on the host's available capabilities and execution |
| Interview modes | Diagnostic, coached preparation and later unseen assessment; one question at a time, deferred assessment feedback and text equivalence | Host instructions are not a standalone speech transport or automatic question-generation backend |
| Rubrics and truthful coaching | Question-specific anchors for motivation, behavioral, scenario, technical and experience-gap answers; exact-claim preservation | Ratings remain provisional coaching judgements requiring calibration |
| Style and comfort | Scoped relevant samples, confirmed preferences and self-reported comfort; transcript/audio distinction | No automatic access to every conversation or inferred personality/confidence model |
| Python contracts | Strict v4 import, plan/session validation, literal spans, frozen rubrics, event history, revision invalidation and report computation | No AI judgement, document fetching, transcription, authentication or transactional multiuser storage |
| Provider portability | References 11–14 and a bundlable runtime with sibling schemas | Bundling is separate from personal-skill synchronization and distribution release |
| Browser inputs | Source-link capture, real PDF/text extraction, CV text and manually maintained evidence | URLs are not fetched; scanned PDFs need separate OCR; imported role plans are not automatically generated |
| Browser audio | Permission-based local recorder, replay/download controls and question speech synthesis where available | No STT or audio-analysis provider; real-device microphone validation is still required |
| Browser handoff | Reviewed written/transcribed answers, declared assistance, session export and copy-to-host coaching packets | Manual handoff only; browser exports are not core-schema assessment records |
| Browser privacy | Optional text persistence with a visible choice; recordings remain in memory and export separately | Browser storage is not a private account system; users must download audio they want to retain |

## Verification recorded

| Check | Result | Interpretation |
| --- | --- | --- |
| Deterministic core suite | **30 tests passed** | Checks consequential schema, provenance, revision, assistance, exposure, coverage and reporting behavior |
| Existing Career Centre regression suite | **62 tests passed** | Existing tested behavior continued to pass in the exercised provider suite |
| Personal skill basic validation | Passed | Validates required skill structure/frontmatter; not a guarantee of host reasoning quality |
| New interview-reference parity | Checked across the personal skill and both provider source skills | Shared interview instructions were aligned; provider-specific existing content was preserved |
| Fresh host forward trial | **Three turns completed with expected refusal to inflate experience and appropriate readiness limits** | A narrow synthetic behavior check, not a real-user study or general proof of reliability |
| Browser unit tests | **20 tests passed** | Covers import/export, evidence preservation, declared assistance, transcript provenance and unscored handoff |
| Browser build and visual/interaction QA | Production build passed; desktop/mobile and core interaction checks recorded in WEB_QA.md | Microphone fallback was observed; actual device audio capture/playback was not established |
| Real microphone/device validation | Not established by this record | Code inspection and a successful build cannot verify actual capture/playback on a user's device |
| Model scoring calibration and learning outcomes | Not established | Requires independent reviewers, real examples and a measured evaluation plan |

The fixtures are fictional and their ratings are supplied test inputs. Passing their report does not assess a real person. The forward trial shows a specific interaction worked; it does not replace a representative evaluation set.

## Integrity rules in the completed core

- Keep Career Passport v4 closed and unchanged. Create a detached source-backed candidate projection, not a silent migration.
- Require a plan/session fingerprint match, valid event order and literal source/transcript spans.
- Name the evaluator and freeze the rubric/version before using supplied ratings.
- Keep original submissions and later transcript revisions distinct. Invalidate old grades after revision.
- Record assistance as `none`, `coached` or `unknown`. Only `none` can contribute to independent assessment; later disclosures can only reduce eligibility.
- Exclude candidate rewrites, coached attempts, diagnostic/practice answers and previously exposed families from independent readiness.
- Use only the latest started assessment, including when that run is incomplete. Do not reuse a prior successful run to conceal a current gap.
- Keep essential evidence gaps visible and require the declared competency/family coverage.
- Keep missing evidence unscored and delivery separate from content.
- Label a sufficient result `provisional_target_met` under the declared unvalidated policy, never a hiring probability or certified skill level.

These checks validate structure and bounded computation. They do not prove factual truth, semantic entailment, independent testing conditions, secure proctoring or the quality of a model's judgement. Exposure outside supplied history remains unknown.

## Compatibility and fallback

The v1 deterministic plan expects a valid Passport v4 projection. Without one, the host can still prepare from a CV, pasted evidence or elicited examples, using a conversational/Markdown record. Do not invent unrelated search preferences or fingerprint data to satisfy the schema.

When Python, `jsonschema`, audio access or persistence is unavailable, state the actual limitation and continue with the useful supported path. Do not claim an unavailable validator ran, that transcript-only input contains acoustic evidence, or that a file/database was saved when it was not.

The browser export format is `browser-companion-1.0`. It is a capture/handoff format with unverified candidate declarations. It must pass through a deliberate review/conversion process before becoming an authoritative core plan/session. Imported ratings or assistance assertions cannot be treated as trusted proof.

## Remaining integration gates

### Connect the existing layers

Add a reviewed browser-to-core converter and session transport. Preserve run boundaries, family exposure, transcript revisions, evidence IDs and assistance declarations. Do not silently promote saved answer counts into competency coverage. Keep the manual host handoff available until the connected path works.

### Connect genuine reasoning and audio services

Use verified host capabilities or explicitly configured server-side provider adapters for role analysis, question generation, evaluation, transcription and audio observations. Preserve provenance and validate structured outputs. Record usable failures rather than fabricate fallback scores or transcripts. Realtime dialogue requires turn handling, cancellation and session-state integration beyond the current recorder.

### Validate human-facing quality

Compare ratings and feedback with independent reviewers on unseen answers. Test question-specific rubrics, multiple defensible scenario answers, truthful experience gaps, material unsupported claims, transcription errors and coached-assessment contamination. Test whether users can improve a new answer, not just repeat a polished rewrite.

### Verify devices, privacy and operations

Complete microphone and playback tests on supported browsers/devices, including interruptions and denied permissions. Verify retention/deletion and export behavior under failures. If a backend or paid service is added, verify identity, authorization, data lifecycle and usage controls for that actual implementation before making corresponding product promises.

## Release interpretation

This record makes no claim about a deployment, public release, pull request, completed real-device microphone pass or calibrated scoring model. Publication and source synchronization require their own observed receipts. Complete the integrated web QA report before assigning a browser test total or broader readiness claim.
