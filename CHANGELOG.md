# Changelog

## 2 January 2027 · Career Centre 4.0.0-beta.50

The first ChatGPT example compares a remote job requiring three office days with your one-day limit. Try it without a CV to get a verdict and one question for the recruiter.

## 31 December 2026 · Career Centre 4.0.0-beta.49

Two jobs can have the same title. When you record an interview or a withdrawal in your job passport, the saved search now updates the application with the matching job ID. Your other application keeps its stage. Private notes stay out of the search summary.

## 30 December 2026 · Career Centre 4.0.0-beta.48

You built the reports. Your team built the dashboards. Before creating a Word CV, Career Centre can flag a sentence that gives you credit for both. If you built both, confirm it in your evidence. This check covers common English phrases and can miss paraphrases.

## 29 December 2026 · Career Centre 4.0.0-beta.46

The Word builder now checks who performed each action when a CV example changes speakers. It flags a director’s approval claimed by the candidate and keeps the candidate’s own contribution. Both plugin editions include the check. The English wording check covers common constructions and still needs a factual review.

## 28 December 2026 · Career Centre 4.0.0-beta.43

Interview Studio rechecks eligibility after a recruiter changes a requirement. When the last eligible job drops out, the pending question is cancelled. You can choose general practice, bring another job or explicitly practise for a specific interview. The original eligibility decision stays visible.

## 28 December 2026 · Career Centre 4.0.0-beta.42

The updated ChatGPT listing explains how to compare roles and practise for the one you choose. In practice mode, get feedback and retry after each answer. In a mock interview, get feedback at the end. The job and interview instructions are unchanged.

## 27 December 2026 · Career Centre 4.0.0-beta.41

The ChatGPT listing describes how to start without a CV, interpret a fit score out of ten and retry an interview question after feedback. The score cannot predict shortlisting. The job search and coaching instructions are unchanged.

## 27 December 2026 · Career Centre 4.0.0-beta.40

Start a job search without uploading a CV. The new ChatGPT starter asks for a role, location and one deal-breaker. It requests employer links when search is available. Interview Studio is unchanged. A separate Gemini chat pilot is available for manual installation.

## 26 December 2026 · Career Centre 4.0.0-beta.39

Interview Studio selects practice targets after excluding skipped jobs. It asks for a retry before giving a corrected answer, explains when help ends a blind mock without a score and offers a six-line final-hour brief. The job workflow now loads separately from interview instructions.

## 26 December 2026 · Career Centre 4.0.0-beta.32

Career Centre checks who did the work before drafting a CV or cover letter. Interview Studio gives you a chance to correct an overstatement before showing a sample answer. Check every claim before sending.

Thanks to [Jarvis Jeason Jacob](https://github.com/Jarvis-J-Jacob) for the fictional Canadian job examples and checks of their evidence and shortlist estimates (#12), the missing document renderer test (#14), the clean test runner (#15) and the setup guide (#17). The Canadian examples check fixture consistency only.

## 25 December 2026 · Career Centre 4.0.0-beta.26

Try an example job ad before sharing a CV. Interview Studio separates your availability from the employer’s schedule. If a limit is ambiguous, it asks you to clarify before drafting a commitment.

## 22 December 2026 · ChatGPT and manual downloads 4.0.0-beta.17

Career Centre checks each CV claim against the facts supplied. Interview Studio flags unsupported claims of decision authority, offers a separate practice retry and preserves the original mock score. The final brief keeps unconfirmed relationships out of your examples.

## 22 December 2026 · ChatGPT and manual downloads 4.0.0-beta.16

A job check leads with a recommendation and distinguishes missing CV evidence from a failed requirement. Interview Studio starts the requested mode directly, asks one practice question at a time and gives a shorter final brief. Updated Word document checks run before processing.

## 22 December 2026 · ChatGPT directory release 4.0.0-beta.15

[Career Centre in ChatGPT](https://chatgpt.com/plugins/plugins_6a565bb471908191a969cffc4aa6296f) covers finding jobs, CV fit, applications and Interview Studio. A role evidence percentage measures how much of the rubric your experience meets. Personal shortlist odds are unknown without calibrated hiring data. A confirmed missing requirement with no accepted equivalent leads to Skip.

[Try the weekday alert example](https://hoplittlebunny.github.io/career-centre/how-it-works.html#job-alerts). The manual ChatGPT skill and Claude plugin include all four Interview Studio modes in beta.15.

## 21 December 2026 · ChatGPT directory release 4.0.0-beta.14

[Open Career Centre in ChatGPT](https://chatgpt.com/plugins/plugins_6a565bb471908191a969cffc4aa6296f) and say “Open Interview Studio”. Paste a job description and your interview time and time zone.

- **Teach me** starts with the company and the job.
- **Practise with me** gives feedback after one answer. Try the same question again.
- **Interview me** saves feedback for the end of the mock interview.
- **Final hour** turns your examples and practice feedback into a short brief.

[Try the four interview modes](https://hoplittlebunny.github.io/career-centre/interview-studio.html) or [read the release notes](https://hoplittlebunny.github.io/career-centre/release-notes.html).

This entry describes the ChatGPT directory release only. The [source package record](release/LATEST.json) and [Claude package record](release/CLAUDE_LATEST.json) remain at 4.0.0-beta.4. Use the ChatGPT link above for the integrated Interview Studio experience.

## 4.0.0-beta.4 — 15 July 2026

- Promoted the recurring-search handoff to a non-negotiable product milestone instead of leaving it as buried closing guidance.
- Added expectation-setting during readiness, a visually separate automation CTA after the first verified search, and a recovery CTA after the first application pack.
- Made ChatGPT Work create the Scheduled task directly after the user supplies cadence, time and timezone; added an exact Work/Scheduled fallback only when the current surface cannot create it.
- Added the provider-correct Claude Cowork `/schedule` route and ordinary-chat handoff without implying that a normal chat created a scheduled task.
- Made the automation offer apply even when every verified role is Maybe or Skip.
- Replaced the weak scheduling string-presence regression with milestone-specific readiness, search, pack, acceptance and fallback checks.
- Added the official Indeed ChatGPT plugin as an optional post-automation discovery extension while keeping employer or authorised-recruiter postings authoritative.
- Kept the Open Door icon in the package and added a release gate requiring explicit upload to every OpenAI directory and composer icon slot.

## 4.0.0-beta.3 — 15 July 2026

- Added an explicit overall CV-strength verdict and optional deeper review during intake.
- Made the first Career Passport an automatic setup output and clarified that the plugin ZIP is installed once.
- Added transparent post-generation CV quality ratings with a revision threshold separate from ATS scoring.
- Added market-localisation contracts for Australia, the United States and India.
- Added explicit compensation-basis storage and local INR lakh rendering after live India testing.
- Passed fresh fictional India and US setup/search journeys, including India portal selection, exact-role verification, honest no-filler behaviour and proactive automation offers.
- Changed ChatGPT scheduling to prefer the existing Work task and its context; kept a disclosed standalone snapshot fallback.
- Added a proactive daily or weekday automation offer after the first successful manual search and documented Claude Cowork scheduling.
- Kept reference-template support available only after an explicit user request.
- Clarified the free positioning: no separate Career Centre subscription, with provider plan and usage limits still applying.
- Expanded both provider suites to 60/60 passing tests.

## 4.0.0-beta.2 — 14 July 2026

- Added multi-CV source registration, cross-version consistency guidance and a constructive first CV review.
- Added an independent qualitative CV diagnostic with impact-ranked extraction, structure, chronology, repetition and writing findings; it never presents a universal ATS score.
- Expanded the Career Passport into one portable Career Evidence File with generated-document version history and source-document provenance.
- Added optional document-language and regional-spelling preferences without adding setup questions.
- Added a complete in-chat CV fallback when Word creation is unavailable, clearly labelled partial.
- Completed an architecture and licence audit of nine supplied open-source CV/writing projects plus the enrichment pack; no third-party code or runtime dependency was imported.
- Expanded both provider suites to 56/56 passing tests.

## 4.0.0-beta.1 — 14 July 2026

- Renamed the public product and installed skill to **Career Centre** while retaining the legacy plugin package ID for compatibility.
- Added a no-cost static launch site, privacy and terms pages, privacy-safe support forms and automatic GitHub Pages deployment.
- Added a direct ChatGPT Skill ZIP with a published SHA-256 checksum.
- Closed submission validation with 44/44 automated contract and Word-document tests passing.
- Prepared the public source repository and OpenAI directory-review materials.

## 4.0.0-alpha.1+codex.20260714134949 — 14 July 2026

- Replaced the unsupported ChatGPT scheduled cross-run-memory promise with an explicit snapshot-backed alert mode.
- Embedded safe profile, preference, evidence and existing role-history snapshots in generated scheduled prompts.
- Added visible continuity disclosure, recent-posting preference and prohibitions on fake run numbers, Passport updates and cross-run-newness claims.
- Added `verified_persistent` mode that fails closed unless the latest Passport can be loaded and saved for the next execution.
- Stabilised role identity guidance around employer posting IDs, external IDs, canonical employer/title and description similarity rather than mutable location labels.
- Added two scheduling regressions; the automated suite is now 44/44 passing.

## 4.0.0-alpha.1+codex.20260714131404 — 14 July 2026

- Made personal CV/resume, reusable CV-base and reference-Word-format requests primary skill triggers, even when generic document tooling is also available.
- Added explicit CV-base/reference-format routing, evidence/reference separation and bundled DOCX validation requirements.
- Added a trigger-contract regression test; the automated suite is now 42/42 passing.
- Closed the personal-Pro reference-format host gate with a natural, no-`@` Work journey and independent two-page Word preview.
- Replaced the ChatGPT skill ZIP and reinstalled the cache-busted Codex plugin build.

## 4.0.0-alpha.1 — 2026-07-14

- Rebuilt the product as a ChatGPT-first skills-only plugin.
- Replaced the four-card setup with adaptive conversational onboarding.
- Separated recommendation decisions from application lifecycle state.
- Added strict evidence provenance and claim-to-source mapping.
- Added exact-posting, salary and employment-type invariants.
- Rebuilt application-pack generation so paired cover letters cannot be silently omitted.
- Added fail-closed run validation and adversarial evaluation fixtures.
- Removed HTML dashboard generation from the default product path.
- Added strict 65%/80% two-page density gates plus explicit rendered visual approval.
- Added portable manifests that avoid leaking local filesystem paths.
- Added public-submission copy, reviewer cases, privacy/terms/support source and release validation.
- Added a deterministic, market-aware readiness summary with exactly seven active-assumption lines.
- Added advanced document preferences for page strategy, section order, optional/omitted sections and reference-Word formatting.
- Added portable feedback and correction history so the Career Passport can improve transparently without a publisher-operated memory service.
- Added global regression tests covering Australia, Canada and the United Kingdom with no cross-market default leakage.
- Added optional advanced CV-field preferences for contact visibility/order, location and work-right display, headline behaviour, date style and section-label overrides.
- Added a `release/LATEST.json` pointer with SHA-256 checksums for the authoritative plugin and Skill ZIPs.
- Added a portable automation configuration and deterministic recurring-search prompt with timezone, role limit, document mode, deduplication and fail-closed rules.
