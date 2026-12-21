# AI Automation Operations Lab

A documented laboratory of AI-assisted automations I design, operate,
validate, and improve in my daily routine as a Systems Analysis and
Development student moving toward a career in technology and cybersecurity.

This repository does not claim that AI output is hand-written code. It
demonstrates the skills behind the workflows: process analysis, rule
design, testing, documentation, and security/privacy awareness. I own the
decisions, the validation, and the final review of every automation here.

## Modules

| # | Module | Status |
|---|---|---|
| 01 | [Inbox triage](case-studies/01-inbox-triage.md) | In daily use |
| 02 | [Deadline and follow-up tracking](case-studies/02-follow-up-tracking.md) | In daily use |
| 03 | [Job-search operations](case-studies/03-job-search-operations.md) | In daily use |
| 04 | [Repository maintenance](case-studies/04-repository-maintenance.md) | In daily use |
| 05 | [Study planner](case-studies/05-study-planner.md) | In daily use |
| 06 | [Daily news briefing](case-studies/06-news-briefing.md) | In daily use |
| 07 | [API testing lab](case-studies/07-api-testing-lab.md) | In progress |
| 08 | [Low-code recreation (Power Automate)](case-studies/08-low-code-recreation.md) | Design complete |
| 09 | [Python replication of a triage rule](case-studies/09-python-replication.md) | Done, with tests |
| 10 | [Multi-AI orchestration](case-studies/10-multi-ai-orchestration.md) | Design complete |

## What this lab can do

- **Triage an inbox by rules**: interview contacts alert immediately,
  automated job alerts are grouped, and generic notices are checked
  for applicability before alarming anyone.
- **Track deadlines and expected replies**, with scheduled checks and
  human-approved follow-ups.
- **Run job-search operations**: grouped vacancy alerts, application
  tracking, interview preparation, and profile maintenance.
- **Maintain public repositories** to a professional standard:
  READMEs, licenses, topics, and structure.
- **Plan studies** around real course progress and deadlines.
- **Brief the day** with up to three high-impact stories, selected by
  explicit relevance criteria.

In progress: API testing and Python replication with unit tests.
Design complete, not yet built: a Power Automate recreation and a
multi-AI orchestration architecture. The full capability map, with
honest status per item, is in
[docs/capabilities.md](docs/capabilities.md).

## Skills demonstrated

Process analysis, rule design, validation and correction loops,
technical documentation, security/privacy awareness, basic software
testing, and Git/GitHub workflow — each tied to a module above, with
limitations stated instead of hidden.

## How each module is documented

Every case study follows the same
[evidence standard](docs/evidence-standard.md): problem, flow diagram,
rules and decisions, test table, sanitized examples, failure cases, and
lessons learned.

## Security and privacy

No credentials, real e-mail addresses, personal data, or internal
information from employers or public agencies are published here. Examples
are synthetic or fully anonymized. See
[security and privacy](docs/security-and-privacy.md).

## Reproduce it yourself

Want to build the same workflows? Start with the
[step-by-step guide](guides/reproduce-it-yourself.md) and the templates
in [`templates/`](templates/).

## Roadmap

See [roadmap.md](roadmap.md) for planned modules and improvements.

## Repository structure

```text
ai-automation-operations-lab/
|-- README.md                  <- project overview and module index
|-- roadmap.md                 <- done vs. planned modules
|-- CHANGELOG.md               <- notable changes, dated
|-- .gitignore                 <- blocks secrets and private data
|-- docs/
|   |-- architecture.md        <- shared design principles + diagram
|   |-- capabilities.md        <- capability map + skills index
|   |-- evidence-standard.md   <- what counts as proof
|   |-- security-and-privacy.md
|   `-- screenshot-policy.md
|-- case-studies/
|   |-- 01-inbox-triage.md
|   |-- 02-follow-up-tracking.md
|   |-- 03-job-search-operations.md
|   |-- 04-repository-maintenance.md
|   |-- 05-study-planner.md
|   |-- 06-news-briefing.md
|   |-- 07-api-testing-lab.md
|   |-- 08-low-code-recreation.md
|   |-- 09-python-replication.md
|   `-- 10-multi-ai-orchestration.md
|-- guides/
|   `-- reproduce-it-yourself.md  <- step-by-step for readers
|-- templates/
|   |-- automation-rules-template.md
|   `-- case-study-template.md
|-- examples/
|   |-- synthetic-inbox.json   <- fictional test data
|   `-- sample-daily-digest.md
`-- evidence/
    |-- README.md              <- how proof artifacts are organized
    `-- screenshots/           <- public pages only, checklist-approved
```
