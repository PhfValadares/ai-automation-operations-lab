# Case Study 02 — Deadline and Follow-Up Tracking

> Last verified: 2026-12-21

> Based on a workflow in daily use since December 2026. Examples are
> synthetic.

## Problem

After an interview or an important e-mail, waiting for a reply is passive:
it is easy to forget when to follow up, or to follow up too early and sound
pushy.

## Design

- Each commitment is tracked with an expected date and a check schedule.
- A specific sender can be monitored so a reply is surfaced immediately.
- If no reply arrives by the agreed date, a polite follow-up is prepared —
  but never sent without my explicit approval.
- Absence of a reply is never interpreted as approval or rejection.

## Test scenarios

| Scenario | Expected result |
|---|---|
| Monitored sender replies | Immediate summary with next steps |
| Expected date passes with no reply | Reminder + follow-up draft for approval |
| Reply arrives through another channel | Tracking closed manually |
| Deadline approaches (e.g., re-enrollment) | Advance reminder with due date |

## Lessons learned

- Tracking converts anxiety into a schedule: there is always a known next
  check date.
- Approval gates protect relationships; automation prepares, humans send.

## Evidence

![Synthetic recreation of a follow-up timeline](../evidence/screenshots/02_follow-up-timeline.png)
