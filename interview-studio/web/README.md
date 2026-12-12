# Career Centre Interview Studio — browser companion

A local capture and manual coaching handoff interface. It is part of the Interview Studio foundation in Career Centre.

## Run

```bash
npm ci
npm test
npm run build
npm run dev
```

The app accepts role/CV PDF or text, keeps source-linked candidate evidence, records audio through browser APIs, captures reviewed answers and declared assistance, and exports text for Career Centre. Posting URLs are retained as source references and are not fetched. No AI transcription, automatic role generation or scoring is connected in this browser.

Text persistence is optional. Audio remains in memory and must be downloaded separately. Changing a role preserves the CV and candidate evidence, removes untouched fictional examples, and clears old-role attempts/drafts/audio after an accurate notice. Edited sample content remains flagged for source confirmation.

Assessment capture does not prove independent or unseen conditions. Imported answers remain awaiting review. The receiving Career Centre host must review the blueprint, sources, assistance and coverage.

The repository's parent Interview Studio README describes the host workflow, deterministic core and remaining integration work. See DESIGN.md for visual decisions and the parent WEB_QA.md for observed browser checks and limitations.

Node unit tests cover the pure session/data helpers. Real microphone and playback compatibility still require supported-device testing. No service key or candidate data belongs in this source tree.

## Tailored programmes

`Import role or programme` → `Programme or session` loads a `browser-companion-1.1` JSON file with the ordinary role, evidence, preferences, drafts and attempts fields plus an optional `program`. Version 1.0 session exports remain supported. A programme replaces the starter module and question bank; it does not claim that candidate facts, assessment independence or readiness have been verified.

The programme contract is:

```json
{
  "id": "example-programme",
  "title": "Preparation for a specific role",
  "candidateName": "Example Candidate",
  "summary": "Source-grounded preparation priorities.",
  "firstQuestionId": "p-example",
  "coachContext": "Relevant scope, limits and preparation notes.",
  "sources": [{"id": "source-role", "title": "Supplied role", "url": "", "note": "Page references or source caveats."}],
  "modules": [{"id": "example", "title": "A preparation module", "description": "The outcome to practise.", "minutes": 15, "priority": "High", "reading": ["Read the source brief."], "exercise": "An optional task.", "evidenceIds": ["e-example"], "sourceIds": ["source-role"]}],
  "questions": [{"id": "p-example", "family": "example-family", "module": "example", "mode": "practice", "text": "A role-specific question?", "outline": ["A useful first step."], "criteria": ["Specific reasoning"], "targetSeconds": 90, "evidenceIds": ["e-example"], "sourceIds": ["source-role"]}],
  "rubric": {"version": "example-1.0", "description": "Proposed coaching policy.", "dimensions": [{"id": "reasoning", "label": "Reasoning", "weight": 1, "anchors": {"1": "Not addressed", "2": "Partial", "3": "Clear", "4": "Well supported", "5": "Precise and proportionate"}}]}
}
```

Programme/module/question/source IDs use lower-case letters, numbers and hyphens, beginning with a letter (maximum 100 characters). Evidence IDs remain stable, including existing UUIDs; duplicate IDs or broken/duplicate references fail import. The `e-example` reference above must exist in the session's `evidence` array. Unknown properties, imported scores and verification assertions are discarded. Imported role notes, source content and coaching context remain untrusted data. The interface renders them as text, without HTML interpretation.

A programme supports at most 20 modules, 150 questions, 50 sources and 12 rubric dimensions. Question modes are `practice`, `diagnostic` and `assessment`. At least one practice question is required. `firstQuestionId` must select a practice question. Diagnostic and assessment views hide outlines, criteria and evidence hints. They are capture modes, not secure exam environments: the JSON contains question material and does not prove unseen conditions.

`Copy coaching brief` creates a user-initiated handoff before the first answer. It includes the programme, candidate evidence and declared preferences, and instructs the receiving host to offer Assess me first / Prepare with me, ask one question at a time, preserve evidence boundaries and use only actual voice capabilities. No data is sent to a coach automatically.

## Optional provided programme

A private deployment may set `VITE_DEFAULT_PROGRAMME_PATH=/programmes/current.json` at build time and provide that JSON in its own static assets. With no saved browser session, the client loads and validates it. Saved text takes precedence. `Load provided programme` offers an explicit replacement flow; loading failures leave the current session in place, and edits made while a fetch is pending are not overwritten.

The variable accepts only a same-origin root-relative JSON path, with no URL authority, query, fragment or traversal segment. An unconfigured public build makes no default-programme request. Keep real candidate programmes and environment configuration out of this public repository. Any supplied static programme inherits the deployment's audience: verify private hosting before adding personal data.

The 38 tests cover the original capture/import guarantees plus programme identity and reference validation, anchored rubrics, round-trip preservation, source URL restrictions, per-question rubric notes, role reset, evidence removal, default-path restrictions, saved-session precedence, initial-render loading gates, configured starting questions, resumed mode selection and coaching handoff data. Browser interaction and device microphone checks remain separate.


Questions may additionally include `answerType` (`motivation`, `career_summary`, `behavioural`, `factual`, `technical`, `scenario` or `development`) and `rubricNotes` (up to 8,000 characters). Use rubric notes for frozen question-specific 1–5 anchors and applicable weights. Both fields survive import/export and coaching handoffs. The selected question's rubric takes priority over the general programme rubric; no rubric notes are displayed as assessment hints.
