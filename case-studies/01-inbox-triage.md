# Case Study 01 — Inbox Triage

> Last verified: 2026-12-21

> Based on a workflow in daily use since December 2026. Examples are
> synthetic.

## Problem

Important messages (interviews, deadlines, security alerts) get buried
under newsletters and automated job alerts. Checking the inbox manually
several times a day wastes attention and still misses things.

## Design

- Urgent checks run separately during the day; only truly urgent items
  interrupt me. Silence means nothing urgent arrived.
- A single evening digest (around 20:00, America/Sao_Paulo) closes the day.
- Interview-related messages are top priority until I change the rule.
- Automated job alerts are grouped into the digest, never sent as alerts.
- The digest ends with the daily news briefing (module 06).

```mermaid
flowchart TD
    A[New message] --> B{Interview or urgent?}
    B -- Yes --> C[Immediate alert]
    B -- No --> D{Automated alert / newsletter?}
    D -- Yes --> E[Group into evening digest]
    D -- No --> F[Include in digest by priority]
```

## Test scenarios

| Scenario | Expected result |
|---|---|
| Recruiter e-mail about an interview | Immediate alert |
| Automated job-board alert | Grouped in evening digest |
| University deadline notice | Highlighted in digest with due date |
| Newsletter | Listed briefly or omitted |
| Nothing urgent all day | No interruptions; digest only |

## Lessons learned

- Separating "interrupt me" from "inform me later" is the core design
  decision; everything else follows from it.
- Rules must be written down, or priorities drift over time.

## Evidence

![Synthetic recreation of an evening inbox digest](../evidence/screenshots/01_synthetic-evening-digest.png)
