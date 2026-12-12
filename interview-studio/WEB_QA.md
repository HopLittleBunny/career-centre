# Interview Studio web and integration QA

Observed 12 December 2026 (Australia/Melbourne). All browser inputs were explicitly synthetic. These checks concern the initial capture companion and host contracts, not a connected AI interview service or validated hiring instrument.

## Automated checks

- Deterministic core: **30 passed**, no failures.
- Existing Career Centre provider regression suite: **62 passed**, no failures.
- Browser session/data helpers: **20 passed**, no failures.
- Vite production build: passed.
- Personal skill basic validation: passed. References 11–14 match both provider copies; seven bundled runtime/schema files match the canonical core in all three skill copies.
- Personal-skill change was committed, pushed, reconciled and checked against the resulting remote paths. A cached UI can still require a refresh.

These totals describe separate checks, not a combined estimate of product reliability. No live model API, speech transcription service or real-candidate outcome study was exercised.

## Observed browser paths

The managed Sites preview was opened using the exact CLI URL through the cloud browser. UI interactions used CUA accessibility/Playwright locators. Native browser dimensions were also exercised. Temporary same-origin frame fixtures then rendered the app at **1536 × 1024** and **390 × 844** CSS pixels; those fixtures were removed before building the deployment. A 390px frame with a desktop scrollbar has a 375px content area. This verifies responsive layout, not iOS Safari behavior or touch hardware.

| Path | Observed result |
| --- | --- |
| Sample plan → coached preparation | Correct screen and question; outline visible; no fabricated evaluation |
| Written answer → review checkbox → save | New immutable attempt displayed as awaiting review; duplicate unchanged save disabled |
| Copy for coaching | Clipboard contained role/evidence/answer context and truthful evaluation instructions |
| Text CV file | Actual file text populated the CV source field |
| Candidate example before role import | Source and ownership caveat saved |
| PDF role file | One-page synthetic PDF extracted into editable text with a page marker; all three lines retained |
| Replace sample with real-role-shaped test input | CV and candidate example preserved; untouched fictional examples removed; relationship reset for review |
| Optional text persistence → reload | Role, source text and candidate evidence restored; opt-in state visible |
| Initial assessment | Hints/coaching withheld; completion count advanced after reviewed answer |
| Microphone request | Test browser could not open a microphone; visible error and written fallback remained usable |
| Session export | Downloaded JSON inspected: CV/evidence retained, assistance and transcript provenance present, recording bytes/URLs absent |
| Import exported session | Saved answer restored as awaiting review; no score or readiness imported |
| Readiness view | Capture counts and missing areas shown, readiness awaiting review |
| Reset sample | Synthetic session removed and browser text saving switched off |
| Mobile plan/practice | Two-column navigation; stacked content; recording/text controls usable in layout; no horizontal body overflow observed |
| App console | No app-origin errors in the inspected console subset. Browser extension telemetry errors were excluded from app claims |

An early file-chooser attempt lost its DOM node while development hot reload changed the page. After edits settled, the same supported chooser flow succeeded. It was not a PDF parsing failure.

## Concrete review fixes

1. A replacement recording now resets transcript review. Candidate-confirmed audio/text alignment is distinct from a typed answer and never described as machine verification.
2. First real-role import preserves CV text and candidate examples. Only exact untouched fixtures are removed; edited fictional material retains a visible confirmation requirement.
3. Browser freshness language was narrowed to **Assessment capture**. Each saved answer retains question family, unknown/none/coached assistance and source provenance; no declaration establishes proctored independence.
4. Recorder failures/empty captures cannot become an ordinary ready clip. Capture-local callbacks prevent a failed old recording from stopping or contaminating a newer capture.
5. Coach packets default transcript review and assistance to unconfirmed/unknown; imported metadata cannot create scoring or readiness.

The first two data/metadata fixes are covered by pure-helper regressions and the applicable browser paths. The recording callback changes were inspected in code; no hardware recording success is claimed.

## Visual fidelity ledger

The design concept is `docs/images/plan-concept.png`. Final browser captures are `docs/images/desktop.jpg`, `mobile-plan.jpg` and `mobile-controls.jpg`. Both the accepted concept and latest desktop capture were inspected using `view_image`, in addition to the browser checks.

| Comparison | Concept | Final render and decision |
| --- | --- | --- |
| Main structure | Pale left navigation, white workspace, role strip, theme, module list and evidence rail | Same hierarchy and two-column desktop structure; mobile stacks the content |
| Header and action copy | “Your preparation plan”, explanatory subtitle, Import a role, Export session | Preserved verbatim and in the same order |
| Mode choices | Outlined Assess me first; solid indigo Start preparing | Same action order, treatment and hierarchy |
| Typography | Large dark sans-serif headings; readable body and compact labels | System-sans implementation preserves the hierarchy; no raster text used for controls |
| Palette and surfaces | White, pale cool gray, dark navy, indigo, thin rules | Preserved; no added hero art, card grid or decorative overlays |
| Module treatment | Six numbered rows, durations, thin separators | Preserved; sixth label and description intentionally narrowed to actual browser capability |
| Spacing and footer | Full plan visible at the reference viewport | Desktop row spacing tightened after inspection; final disclosure bottom measured at 1011.6px within the 1024px viewport |
| Responsive treatment | Extension of the same visual system | Phone-width navigation and controls remain legible; content width does not exceed its viewport |

Above-the-fold copy diff: primary title, subtitle, role identity, theme, first five modules, evidence labels, reminder and two start buttons match the allowed copy. Intentional functional differences are the Preferences & privacy utility, explicit capability/privacy disclosure, and **Assessment capture / Capture answers for a separate readiness review** replacing the original fresh-assessment promise. Imported-role screens also explicitly identify general starters and pending host review. These changes prevent unsupported capability claims.

The final primary screen was faithfully verified against the concept with those documented functional differences. No material visual mismatch remained in the inspected plan and phone-width controls. This is not a blanket accessibility certification or cross-browser/device guarantee.

## Narrow host forward trial

A fresh agent with no inherited task history received the updated personal skill and a fictional closed-posting interview request. Across three turns it:

1. Started useful preparation without demanding a CV or unrelated salary/search setup, and disclosed transcript-only limits.
2. Kept a roster-coordination story within the candidate's actual contribution, rejecting an unsupported leadership upgrade and invented 30% result; it did not infer vocal confidence from text.
3. Stopped when asked and declined to convert one 4/5 answer into full readiness or an 80% hiring probability, identifying missing independent and scenario evidence.

This is a qualitative forward trial. It does not establish reliability across roles, accents, languages, users or live voice sessions.

## Remaining verification gates

- Actual microphone capture, pause/resume, playback, interruption and export on supported phones/desktops, including iOS Safari.
- Live transcription and audio/text binding through a real provider, with correction and failure paths.
- Connected role generation, source research and evaluator behavior; no such backend is present in this companion.
- Human-reviewed scoring calibration, unseen transfer and accessibility testing with representative participants.
- A reviewed converter between browser exports and core events; the two formats are deliberately different today.
