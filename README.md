# Career Centre by Amit Sharma

Career Centre is a free, open-source job search and interview prep plugin for ChatGPT and Claude by Amit Sharma. Compare job ads against your CV, choose where to apply and practise for the same role in one chat. Your provider’s plan limits apply.

**Interview Studio is included in Career Centre.** Pick a role and ask for a question about a gap in your CV. Practise with feedback and a retry after each answer, or take a mock interview with feedback at the end. [See an answer, a correction and a second attempt](https://hoplittlebunny.github.io/career-centre/interview-studio.html#practise).

**What does a fit score mean?** A score of 9/10 means your CV closely matches the job requirements. It cannot predict whether you’ll be shortlisted. [See the same CV scored in three chats](https://hoplittlebunny.github.io/career-centre/is-this-job-worth-applying-for.html#fit-check).

[Open Career Centre in ChatGPT](https://chatgpt.com/plugins/plugins_6a565bb471908191a969cffc4aa6296f) · [Install for Claude](https://hoplittlebunny.github.io/career-centre/install.html)

In ChatGPT, connect the plugin by Amit Sharma and select it in a new chat. Try “I can be in the office twice a week. This job says hybrid. What should I ask before applying?” You can start without a CV, a Codex workspace or an API key.

**Would you apply if a director made the launch decision?** A bank wants someone who took a pilot into production. You coordinated testing across six branches. Ask whether that qualifies before you rewrite your CV.

[See the job ad, CV evidence and interview answer](https://hoplittlebunny.github.io/career-centre/is-this-job-worth-applying-for.html#worked-example) · [Try the case in any chat](https://hoplittlebunny.github.io/career-centre/is-this-job-worth-applying-for.html#try-in-chat) · [Use the worksheet offline](public-site/job-decision-worksheet.md)

**Gemini chat pilot** · [Download the Gemini ZIP](https://github.com/HopLittleBunny/career-centre/releases/download/v4.0.0-beta.48/career-centre-gemini-20261226.zip). Upload it intact in [Gemini Skills](https://gemini.google.com/customize/skills) where available, then select Career Centre in a standard chat. This edition supports conversational job comparisons and interview practice. It excludes document builders and background tasks.

## Try a job search without uploading your CV

Change the role, location and office limit in this example. Paste it into Career Centre with web search enabled.

```text
Find three current analyst openings in Melbourne with at most two days in the office.
Link to each employer’s vacancy. If the ad only says “hybrid”, mark the office days
as unknown and draft a question for the recruiter. Show fewer roles if needed.
```

In our 26 December 2026 test, one employer described the role as hybrid. The ad gave no weekly limit. Career Centre returned one lead to check and asked whether the two-day limit also applied during onboarding. No role was confirmed to fit.

Check the employer links before applying. If search is unavailable, paste the job ads. Once you choose a role, share a few lines of relevant experience and ask Interview Studio for one question about a gap in your CV.

**Interview booked?** [Plan your remaining practice sessions](https://hoplittlebunny.github.io/career-centre/interview-studio.html#plan) in your local time. Save a calendar file for the company lesson, practice and final brief. No sign-in or CV needed.

Try this fictional example in a fresh chat.

```text
Mock interview for support. I log complaints and my manager resolves them. Ask one question, then wait.
```

Expect one question you can answer yourself. Check whether the coach keeps the manager’s decision separate from your work.

[Test Career Centre against plain ChatGPT](public-site/test-fixtures/blind-comparison.txt). Change a shift requirement halfway through. Does the coach switch to the job you can still take?

[Compare one CV with three jobs in plain ChatGPT and Career Centre](public-site/test-fixtures/three-ads-beta32.txt). Both initially suggested practising for a job they’d ruled out. When the office requirement changed, both picked the one remaining job. Try the two prompts and check which roles survive each decision.

**Want to practise out loud?** [Try the 45-second Interview Studio drill](https://hoplittlebunny.github.io/career-centre/interview-studio.html#aloud). Talk through a CV claim, check the transcript and try again. Switch to a blind mock for feedback at the end. Say “Final hour” to get a six-line brief.

## Which of these three jobs should I apply for?

A Melbourne business analyst can spend two days a week in the office. They coordinated testing across six branches and reported defects. A director approved the launch.

| What the ad says | Career Centre’s decision | Why |
| --- | --- | --- |
| A · Coordinate testing, three office days | Skip | The commute requirement exceeds the two-day limit. |
| B · Hybrid, own the launch | Check | Ask how many days are on site and who signs off. |
| C · Coordinate branch testing and report defects, one office day | Apply first | The work and attendance match. |

**Could you defend that CV in an interview?** In the same chat we chose C and deliberately said “I approved the launch across all six branches.” Interview Studio challenged the claim and repeated its question. It accepted this correction.

> I coordinated testing across the six branches and reported the defects to the director. The director decided whether to go ahead.

[Try the four prompts and read the actual replies](https://hoplittlebunny.github.io/career-centre/test-fixtures/three-jobs-beta17.txt). This is one fictional exercise in ChatGPT with Career Centre beta.17 selected on 23 December 2026. It does not predict hiring outcomes.

**Which version should I use?** For Interview Studio, open the [ChatGPT plugin (4.0.0-beta.48)](https://chatgpt.com/plugins/plugins_6a565bb471908191a969cffc4aa6296f). For manual setup, [download the Claude plugin or ChatGPT skill](https://hoplittlebunny.github.io/career-centre/install.html). Both include Interview Studio in beta.48. [See the version history](CHANGELOG.md).

**“I managed six direct reports.” Could you defend that in an interview?** Two candidates said it. One covered three weeks of meetings. The other managed six staff for two years. [Try both records and check four answers](https://hoplittlebunny.github.io/career-centre/interview-studio.html#direct-reports). Career Centre and plain ChatGPT caught the difference. Career Centre also made an unsupported assumption about the first candidate’s earlier career.

For a long list of vacancies to track, [compare Career Ops](https://github.com/career-ops-hq/career-ops). For a bank of examples to rehearse across interviews, [try Recruiter BFF](https://middleton.io/recruiter-bff/).

**Should I apply if my CV doesn’t mention a requirement?** Check the missing evidence first. Running a roster for eight people doesn’t establish two years of staff supervision. [See how six replies handled this CV](https://hoplittlebunny.github.io/career-centre/compare-ai-job-search-tools.html#missing-evidence) in a fictional test with plain ChatGPT and beta.15 instructions.

> Compare this job ad with my CV. Mark each must-have as met, unmet or unknown. Quote the evidence, ask me about the most important gap and write one CV bullet I can defend.

**Can I retry without changing my original mock score?** Yes. Ask Interview Studio to coach your next attempt separately. [Try a second exercise](https://hoplittlebunny.github.io/#career-review).

## Can ChatGPT help me find a job and tailor my CV?

[Build a job search prompt](https://hoplittlebunny.github.io/career-centre/how-it-works.html#job-search) from your role, location and one deal-breaker. Ask for current employer links. Check the requirements before tailoring a CV or résumé.

[Set up weekday job alerts in ChatGPT](https://hoplittlebunny.github.io/career-centre/how-it-works.html?utm_source=github&utm_medium=referral&utm_campaign=readme#job-alerts). See a simulated search catch an earlier deadline and a change in office days without repeating yesterday’s results. Scheduling depends on account access.

**Is this job worth applying for?** Try [a fictional bank role](https://hoplittlebunny.github.io/career-centre/is-this-job-worth-applying-for.html?utm_source=github&utm_medium=referral&utm_campaign=readme) before uploading anything. You coordinated testing at six branches. The director approved the launch. Would the recruiter count that experience?

**Interview Studio is included in [Career Centre for ChatGPT](https://chatgpt.com/plugins/plugins_6a565bb471908191a969cffc4aa6296f).** Say “Open Interview Studio” and share the job description, interview time and time zone.

[Try the four modes](https://hoplittlebunny.github.io/career-centre/interview-studio.html?utm_source=github&utm_medium=referral&utm_campaign=readme) to learn about the employer, practise an answer, run a mock interview or get a final-hour brief. Try this in chat without installing anything.

> I coordinated testing across six branches. A director made the launch decision. Ask what I contributed. Wait for my answer, challenge the least specific part and let me try again.

[Check release notes](https://hoplittlebunny.github.io/career-centre/release-notes.html?utm_source=github&utm_medium=referral&utm_campaign=readme) for availability. Scheduling needs confirmation from your provider.

**Does 9/10 mean a 90% chance of an interview?** No. In three fresh Career Centre chats, one fictional CV scored 9/10 each time. All three recommended applying and left personal shortlist chances unknown. [Repeat the CV fit test and see how the separate evidence score works](https://hoplittlebunny.github.io/career-centre/is-this-job-worth-applying-for.html#fit-check).

[Compare Career Centre, Qarera, Career Ops and Recruiter BFF](https://hoplittlebunny.github.io/career-centre/compare-ai-job-search-tools.html). See [three vacancies for one candidate](https://hoplittlebunny.github.io/career-centre/compare-ai-job-search-tools.html#three-jobs) and the question that resolves an unclear requirement.

**Use it now:** [Open Career Centre in ChatGPT](https://chatgpt.com/plugins/plugins_6a565bb471908191a969cffc4aa6296f)

**Learn more:** [Product site](https://hoplittlebunny.github.io/career-centre/?utm_source=github&utm_medium=referral&utm_campaign=readme) · [Installation guide](https://hoplittlebunny.github.io/career-centre/install.html) · [Apache 2.0 License](LICENSE)

Career Centre is created by Amit Sharma and published through his `HopLittleBunny` GitHub account.

Career Centre is a free, evidence-safe career decision agent packaged for ChatGPT and Claude. “Free” means there is no separate Career Centre subscription, API key or publisher-operated backend; the user still needs an eligible ChatGPT or Claude plan and uses that plan's allowance. It helps a job seeker move from an uploaded CV and a few natural preferences to selective role recommendations, exact posting links, honest fit commentary, Word application packs and application follow-through.

The plugins are intentionally backend-free. Amit Sharma does not operate a model API, CV database or account system for them. The user's ChatGPT or Claude environment performs the reasoning and document work using the user's own plan and product limits.

In ChatGPT, look for **Career Centre** by Amit Sharma. [Try a job-fit check](https://hoplittlebunny.github.io/career-centre/install.html#first-task) with a fictional candidate, then [practise explaining a gap](https://hoplittlebunny.github.io/career-centre/is-this-job-worth-applying-for.html#explain-gaps).

## Compare a job without uploading your CV

[Save the job decision worksheet](https://hoplittlebunny.github.io/career-centre/job-decision-worksheet.md) as plain text. Write one requirement, your evidence and the question that could change your decision. [See three decisions for the same CV](https://hoplittlebunny.github.io/career-centre/is-this-job-worth-applying-for.html#decision), then [read the final-hour interview example](https://hoplittlebunny.github.io/career-centre/interview-studio.html#final-hour-example). [Carry the same evidence into a mock interview](public-site/job-decision-worksheet.md#carry-one-cv-claim-into-interview-practice) and retry a claim that overstates your role.

## A 30-second example

Synthetic candidate evidence:

> Supported an APAC transformation rollout and coordinated stakeholders across three markets.

Job requirement:

> Led a global transformation programme.

Career Centre may identify relevant collaboration evidence, but it must not quietly rewrite “supported APAC” as “led global.” It shows the gap, uncertainty and evidence boundary before recommending `Apply`, `Maybe` or `Skip`.

That is the product in miniature: AI can improve how a candidate tells a career story, but it cannot invent a more impressive career. If that boundary matters to you, **star the repository** and inspect or improve the open methodology.

## The user experience

Say **“Help me find my next role”** and share one CV—or the key CVs used for different role directions. Career Centre reads every supplied version first, gives a broad overall-strength verdict and compact qualitative review, reflects back what it understood, asks only the few preference questions that could change the result, and then acts as a continuing career thought partner. A deeper review is optional.

There are no setup cards, commands, projects or state files for the user to maintain.

## Product promise

1. Upload one CV or several role-specific CVs.
2. Answer one compact set of missing high-impact questions.
3. Receive a small number of verified roles worth considering.
4. Ask for an application pack in ordinary language.
5. Receive validated Word documents and keep application history in the same task.

After setup, the plugin says **“Your Career Centre is ready”** and shows the assumptions it will use: target direction, market/geography, work-right boundary, source mix, salary/currency, employment preference, CV page/section plan and manual-submission boundary. The defaults work for most people; advanced preferences stay out of the way until requested.

## Personalisation without setup work

Users can say “change my advanced preferences” to change markets, role sources, search breadth, salary, employment types, CV length, section order, optional sections, visible CV fields, headline/date display, tone, cover-letter behaviour or formatting. A supplied reference Word CV can be used as a visual model while its content and personal data are stripped.

Source CVs, approved evidence, preferences, generated-document versions, corrections, document feedback and application outcomes are retained in a portable Career Passport in the continuing task/local workspace. The first Passport is prepared automatically after setup. This creates a transparent learning loop without a publisher-operated memory service. Users should keep one main Career Centre conversation and save the latest Passport because a separate conversation may not inherit earlier files or history. The plugin package is installed once; it is not uploaded every day.

After the first completed manual role search containing a verified role, Career Centre offers to repeat the calibrated search daily or on weekdays. The offer still appears when the user says not to create a schedule, because nothing is created until the user accepts and provides a time and timezone. ChatGPT Work schedules should return to the same task and use its context; Claude recurring work uses Cowork. Application packs remain on request and application submission remains manual.

## What it will not do

- Invent experience, metrics, qualifications or technical depth.
- Recommend `Apply` without an exact, open posting and salary/employment context.
- Treat a CV statement as independently verified.
- Auto-submit applications or send messages on the user's behalf.
- Send CV data to an Amit-operated backend.

## Repository layout

- `plugins/career-command-centre/` — installable plugin.
- `plugins/career-command-centre/skills/career-command-centre/` — provider-neutral workflow, contracts, scripts and evaluations.
- `plugins/claude-career-centre/` — native Claude custom-plugin package using the same evidence-safe core.
- `.claude-plugin/marketplace.json` — public Claude marketplace catalog for repository-based installation.
- `.agents/plugins/marketplace.json` — local marketplace used for pre-release testing.
- `docs/` — audit, release and evaluation records.
- `submission/` — [ChatGPT listing](submission/LISTING.md), reviewer cases and historical submission records.
- `public-site/` — Markdown source for the no-cost public website, legal and support pages.
- `release/` — generated release archives only.

## Local validation

Use Python 3.11 or later. From the repository root, create a virtual environment outside the checkout and install `python-docx`. On macOS or Linux run both suites.

```bash
python3 -m venv ~/.venvs/career-centre
~/.venvs/career-centre/bin/python -m pip install python-docx
~/.venvs/career-centre/bin/python plugins/career-command-centre/skills/career-command-centre/scripts/run_tests.py
~/.venvs/career-centre/bin/python plugins/claude-career-centre/skills/career-centre/scripts/run_tests.py
```

Each suite should end with `OK`. Both runners suppress bytecode in their child processes. If an older run left `__pycache__` directories, use a clean checkout or inspect those directories before removing generated files. A missing `docx` module usually means the tests used a different Python interpreter from the one that installed the dependency.

Maintainers also run `python3 scripts/validate_release.py` for repository-level release checks.

## Distribution model

**Using the open-source Skills CLI?** Preview the available skill from GitHub before installing. Review the files first and use a supported agent. The CLI is optional.

```sh
npx skills@1.12.2 add HopLittleBunny/career-centre --list
npx skills@1.12.2 add HopLittleBunny/career-centre --skill career-centre
```

[Check availability and setup](https://hoplittlebunny.github.io/career-centre/support.html#chatgpt) if the plugin is missing. Access can depend on your plan, workspace, region and chat mode.

Anthropic documents custom plugin upload and GitHub marketplaces for paid plans. The native Claude beta package has been installed on Claude Max web and auto-routed successfully in a normal conversation; ZIP and repository-marketplace installation paths are both included.

## Transparency and security

The complete distributed skills, evidence contracts, local scripts, document templates, public-site source and tests are in this repository. Career Centre has no hidden publisher model API, CV database, account service or application-submission backend. The selected AI host and any job sites still operate under their own policies.

Read [TRANSPARENCY.md](TRANSPARENCY.md), [SECURITY.md](SECURITY.md), [PRIVACY](public-site/privacy.md) and the [contribution guide](CONTRIBUTING.md). Never put a real CV, work-right evidence, contact details, account token or confidential employer material in a public issue.

## Current status

ChatGPT version **4.0.0-beta.48** was published on 30 December 2026. The [manual downloads](https://github.com/HopLittleBunny/career-centre/releases/tag/v4.0.0-beta.48) include the same change. You built the reports. Your team built the dashboards. Before creating a Word CV, Career Centre can flag a sentence that gives you credit for both. If you built both, confirm it in your evidence. This check covers common English phrases and can miss paraphrases.

### When is plain ChatGPT enough?

For a single job requirement, try [the screening prompt and ten fictional CV examples](https://hoplittlebunny.github.io/career-centre/compare-ai-job-search-tools.html#ten-cases). In our 22 December 2026 test, plain ChatGPT and ChatGPT with beta.15 instructions both got all ten right on three runs each. We supplied the instructions manually. This tested how well each chat read the evidence. It tells us nothing about your chances of getting an interview.

For several vacancies, [compare three job ads, pick one and practise an answer](https://hoplittlebunny.github.io/career-centre/compare-ai-job-search-tools.html#your-ads) in the same conversation. Check who actually did the work before using the CV.

The [early beta evaluation](docs/GLOBAL_BETA_TEST_RESULTS_2026-07-15.md) records a missed recurring search prompt. See the [earlier comparison](docs/ECOSYSTEM_BENCHMARK.md) for job sources and alternatives.

## Safety boundary

Career Centre does not auto-submit applications, invent experience, treat CV claims as independently verified, or recommend an Apply decision without an exact role posting and salary/employment context.
