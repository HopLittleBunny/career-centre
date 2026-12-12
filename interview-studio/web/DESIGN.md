# Interview Studio: accepted implementation reference

Design reference: `interview-studio-plan-concept.png`, generated 12 December 2026 at 1536 × 1024 and visually inspected before implementation. The reference is a design artifact, not a functional screenshot.

## Locked visual system

- Main background true white; navigation a very pale cool gray (`#f3f5fa`). Navy text `#10132c`, slate text `#505971`, indigo action color `#3d35ce`, pale selected fill `#ecebff`, rules `#dce1eb`.
- Sans-serif system font, strong 40px primary title at the reference viewport, 30px secondary headings, 20px navigation and body at that viewport. Smaller laptop sizes use 34/26/17px. Normal UI labels remain at least 14px. Body line height 1.5.
- Sidebar 267px at 1536px, 225px at smaller desktop widths. Main padding 34px. Open layout, thin horizontal rules, one vertical divider for the starting-point rail. No generic card grid or imagery.
- Buttons: outlined secondary, solid indigo primary; 6px radius; 48px minimum target height. No button arrows. Icons: 22px thin, rounded outline list, document, play, checked box. SVG only for functional icons.
- Main screen component order: heading and import/export tools; role identity; likely themes and two mode buttons; module list and evidence rail; capability note. Six module rows with durations and small index blocks.
- Navigation labels: Preparation plan, Your evidence, Practice studio, Readiness. Responsive version becomes a two-column navigation strip and stacks the evidence rail below modules.
- Motion only for focus/selection transitions; respect reduced motion. No fake waveform or invented speaking activity.

## Allowed copy

Preserve the reference's preparation heading, subtitle, sample role identity, themes, mode buttons, module names/descriptions/durations, evidence labels, reminder and navigation. Browser capabilities can add task-required controls on other screens.

## Required intentional differences

The bottom prototype note is a truthful capability statement: this browser companion records/replays audio, extracts PDF text, captures typed answers and exports them. AI transcription and scoring happen in the Career Centre conversation and are not represented as connected browser services. Imported role notes are unreviewed and generic practice is labelled. Untouched sample evidence is removed when replacing the fictional role. Candidate evidence and CV text are preserved; edited sample material remains flagged for confirmation. The source import screen includes a link as provenance, not a claim that the browser fetched it. Persistent browser storage is opt-in.

## Component inventory

AppShell, Navigation, PlanView, EvidenceView, StudioView, ReadinessView, ImportDialog, PreferencesDialog, RecordingControls, AnswerHistory, useRecorder, storage and export utilities. Practice mode has an evidence outline; assessment modes hide hints, record declared assistance, and save attempts without rating. All screens offer text interaction. Recording begins only after an explicit click and stops when leaving the view.

The sixth browser module is intentionally labelled **Assessment capture**, with description **Capture answers for a separate readiness review.** The companion cannot establish fresh-question independence by itself. The host and deterministic core retain the separate unseen assessment contract.
