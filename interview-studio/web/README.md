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
