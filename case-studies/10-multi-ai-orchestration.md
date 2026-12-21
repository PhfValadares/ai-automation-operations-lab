# Case Study 10 — Multi-AI Orchestration (Design)

> Last verified: 2026-12-21

> Design module. This documents how the automations in this lab would
> be extended to consult more than one AI model through official APIs.
> No API integration has been built yet, and no access to mobile AI
> apps or third-party accounts is claimed. The design is complete;
> implementation with synthetic data is the next step and will be
> recorded here with evidence when done.

## Goal

Use each model for what it does best — drafting, second-opinion
review, comparison of answers — while keeping one operator, one set
of rules, and one human approval gate.

## Design principles

1. **Official APIs only.** Models are reached through provider APIs
   with the operator's own keys, stored in a secure vault — never by
   automating consumer apps or sharing account sessions.
2. **Least data per call.** Each request carries only the minimum
   context the task needs. Personal data, credentials, and private
   messages never leave the operator's environment.
3. **Synthetic examples.** Development and testing use fictional
   inputs, following the screenshot and evidence policy of this lab.
4. **Human approval stays.** External sends, publications, and
   account changes always require explicit human confirmation,
   regardless of which model drafted the content.
5. **Cost and rate awareness.** Every integration defines a budget
   cap, timeout, and fallback behavior before it is enabled.

## Proposed architecture

```mermaid
flowchart TD
    A[Operator request] --> B{Task type}
    B -- Draft / summarize --> C[Primary model]
    B -- Review / critique --> D[Second model via API]
    B -- Compare options --> E[Both models, same prompt]
    C --> F[Operator validation]
    D --> F
    E --> F
    F -- Approved --> G[Deliver / publish]
    F -- Rejected --> H[Revise rules or prompt]
    H --> A
```

## Routing table (planned)

| Task | Route | Why |
|---|---|---|
| Daily operations (modules 01–06) | Primary model | Context and memory already live there |
| Code/profile review | Second model | Independent second opinion |
| High-stakes text (public posts) | Both, compare | Catch tone and factual issues |
| Anything with personal data | Primary only, minimal context | Reduce exposure surface |

## Security rules

- API keys live in a secure vault; they never appear in code,
  commits, screenshots, or chat.
- Prompts sent to external APIs are logged locally (without secrets)
  so every call is auditable.
- Provider data-retention settings are reviewed before first use.
- A kill switch disables all external model calls in one step.

## Build checklist (next step)

- [ ] Choose one provider API and create a study account.
- [ ] Store the key in a secure vault; verify it never reaches Git.
- [ ] Implement a minimal review call with synthetic input only.
- [ ] Add budget cap, timeout, and fallback; test failure modes.
- [ ] Capture public-safe evidence per the screenshot policy.
- [ ] Record costs, latency, and quality differences honestly here.
