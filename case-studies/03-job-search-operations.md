# Case Study 03 — Job-Search Operations

> Last verified: 2026-12-21

> Based on workflows used during a real internship selection process in
> December 2026. Examples are synthetic; no employer-internal information
> is included.

## Problem

A selection process concentrates many tasks in a few days: understanding
the role, preparing answers, updating the résumé, reviewing public
projects, and tracking deadlines — while studying and working.

## Design

- **Role analysis**: extract the actual activities of the position and map
  my experience to each one, honestly separating what I know, what I have
  practiced, and what I am still studying.
- **Interview simulation**: one question at a time, with feedback after
  each answer, based on the role's real activities.
- **Study guide**: a structured document covering the role, likely
  questions, and technical topics to review.
- **Portfolio review**: check public repositories the way an interviewer
  would see them; fix inconsistencies before sharing the link.
- **Follow-up tracking**: module 02 handles the wait for the result.

## Test scenarios

| Scenario | Expected result |
|---|---|
| Answer invents experience I do not have | Flagged and rewritten honestly |
| Repository README references a renamed file | Detected in review, fixed before sharing |
| Interviewer asks about a tool I only studied | Answer states study level, no fake practice |

## Lessons learned

- Honesty about skill level is a feature: it builds trust and avoids
  traps in technical follow-up questions.
- Reviewing your own portfolio as an outsider finds embarrassing issues
  early, when they are cheap to fix.

## Evidence

![Synthetic recreation of a job-search board](../evidence/screenshots/03_job-search-board.png)
