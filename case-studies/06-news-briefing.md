# Case Study 06 — Daily News Briefing

> Last verified: 2026-12-21

## Problem

Following the news manually costs time and attention, and most headlines
have no practical impact on study, work, or career decisions. The goal is a
short, trustworthy briefing: at most three stories per day, selected by
impact, delivered together with the evening inbox digest (around 20:00,
America/Sao_Paulo).

## Topic priorities (defined by me)

1. Brasília / Federal District
2. Technology and cybersecurity
3. Public sector
4. Internships and education
5. Job market
6. Economy

## Flow

```mermaid
flowchart TD
    A[Collect candidate headlines] --> B[Check source and publication date]
    B --> C[Score impact and topic priority]
    C --> D{Top 3 by score?}
    D -- Yes --> E[Write 2-3 line summary with source link]
    D -- No --> F[Discard]
    E --> G[Attach to evening digest]
```

## Selection rules

- Maximum of three stories; fewer is acceptable on slow news days.
- Every story must name its source and link to the original article.
- Publication date is checked; old stories republished as new are rejected.
- Impact beats curiosity: a story must plausibly affect my city,
  studies, career, or field of interest.
- No opinion or editorializing in the summary; facts first, then why it
  matters in one line.

## Impact scoring (simple rubric)

| Criterion | Points |
|---|---|
| Directly affects Brasília/DF or my routine | 0–3 |
| Matches a priority topic | 0–2 |
| Affects jobs, internships, or education | 0–2 |
| Time-sensitive (deadline, change taking effect) | 0–2 |
| Source reliability | 0–1 |

## Test scenarios

| Scenario | Expected result |
|---|---|
| Major cybersecurity incident with national impact | Included, ranked by score |
| Celebrity gossip with high traffic | Excluded (no practical impact) |
| Old article recirculating on social media | Excluded after date check |
| New public internship program announced | Included (education + job market) |
| Slow news day, only one relevant story | Briefing ships with one story |

## Synthetic example output

> **Today's briefing (example with fictional stories)**
> 1. *Federal District opens applications for a technology internship
>    program* — applications close next week; relevant to the job search.
>    Source: Example News, today.
> 2. *New guidance published on protecting personal accounts* — practical
>    steps for enabling two-factor authentication. Source: Example Tech.
> 3. *University extends re-enrollment deadline* — affects semester
>    planning. Source: Example Education.

## Decisions and adjustments

- Three stories maximum: chosen to keep the digest readable in two minutes.
- Evening delivery: closes the day and helps plan the next one.
- Topic list is Pedro's; it can be changed at any time and changes are
  recorded here with dates.

## Lessons learned

- A written rubric makes selection consistent and explainable.
- Date checking prevents the most common briefing error: stale news.
- Limiting output size is a feature, not a limitation.

## Next improvements

- Track which stories I actually open to refine the rubric.
- Add a weekly one-line retrospective of the most impactful story.

## Evidence

![Synthetic recreation of a news briefing](../evidence/screenshots/06_news-briefing-sample.png)
