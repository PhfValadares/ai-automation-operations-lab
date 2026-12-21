# Capabilities — What This Lab Can Do

This page maps every capability demonstrated in this repository to the
module that proves it, and separates what runs today from what is
designed or in progress. Nothing here is claimed beyond its evidence.

## In daily use

| Capability | Module | How it works |
|---|---|---|
| Inbox triage with priority rules | 01 | Interview-related mail alerts immediately; automated job alerts are grouped into digests; generic notices are checked for applicability before alarming |
| Deadline and follow-up tracking | 02 | Commitments, expected replies, and review dates are tracked with scheduled checks and human-approved follow-ups |
| Job-search operations | 03 | Vacancy alerts grouped, application state tracked, interview preparation and profile maintenance documented |
| Repository maintenance | 04 | READMEs, licenses, topics, and structure audited and standardized across public repositories |
| Study planning | 05 | Course progress mapped to skills; study sessions planned around real deadlines |
| Daily news briefing | 06 | Up to three high-impact stories selected by explicit relevance criteria, not by volume |

## In progress

| Capability | Module | State |
|---|---|---|
| API testing | 07 | First cases executed against a public fake API; client-based testing is the next session |
| Python replication | 09 | Triage rule reimplemented in Python with unit tests; more rules planned |

## Design complete (not yet built)

| Capability | Module | State |
|---|---|---|
| Low-code recreation | 08 | Full Power Automate flow design and trade-off analysis; hands-on build pending a study environment |
| Multi-AI orchestration | 10 | Architecture for consulting multiple models via official APIs, with least-data routing and a human approval gate; implementation pending API access |

## Operating principles behind every capability

1. **Human approval gate** — nothing is sent, published, or changed
   externally without explicit human confirmation.
2. **Least data** — each workflow uses only the minimum information
   the task needs; examples are synthetic or anonymized.
3. **Evidence standard** — real proof and recreation are always
   labeled; see [evidence-standard.md](evidence-standard.md).
4. **Failure honesty** — limitations, false alarms, and corrections
   are documented, not hidden.
5. **Reproducibility** — rules and templates are written so another
   person can rebuild each workflow; see the
   [reproduce-it-yourself guide](../guides/reproduce-it-yourself.md).

## Skills demonstrated

- Process analysis and rule design for repetitive knowledge work
- Prompt/rule engineering with validation and correction loops
- Technical documentation: case studies, diagrams, test tables
- Security and privacy awareness: data minimization, screenshot
  policy, secret handling
- Basic software testing: unit tests (Python), API test cases
- Version control workflow: Git/GitHub, licenses, repository hygiene
- Honest status reporting: done vs. in progress vs. design only
