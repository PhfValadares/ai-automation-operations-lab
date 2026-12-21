# Case Study 08 — Low-Code Recreation (Power Automate)

> Last verified: 2026-12-21

> Design module. This documents how the inbox-triage digest (module 01)
> would be rebuilt with Microsoft Power Automate. The flow design is
> complete; hands-on build in a Microsoft 365 environment is the next
> step and will be recorded here with evidence when done. No claim of
> prior Power Automate experience is made.

## Goal

Recreate the evening digest workflow with low-code tooling and compare
the design trade-offs against the AI-assisted version.

## Flow design

```mermaid
flowchart TD
    A[Recurrence trigger: daily 20:00] --> B[Get emails: last 24h, unread]
    B --> C{Interview-related?}
    C -- Yes --> D[Flag as top priority]
    C -- No --> E{Automated alert?}
    E -- Yes --> F[Group count only]
    E -- No --> G[Add to digest list]
    D --> H[Compose digest message]
    F --> H
    G --> H
    H --> I[Send digest to myself]
```

## Mapping: AI-assisted version vs. Power Automate

| Concern | AI-assisted (module 01) | Power Automate design |
|---|---|---|
| Priority judgment | Semantic, rule-guided | Keyword/condition based |
| Schedule | Configured digest time | Recurrence trigger |
| Grouping alerts | Summarized by category | Count + filter actions |
| Approval gate | Human approves external sends | Flow sends only to myself |
| Maintenance | Edit written rules | Edit flow steps in designer |

## Expected trade-offs

- Low-code wins on predictability and corporate governance (audit,
  connectors, licensing) — relevant in public-sector IT.
- AI-assisted wins on semantic judgment (understanding that a message is
  interview-related without exact keywords).
- The realistic corporate answer is often both: deterministic flow for
  transport, AI for classification, human for approval.

## Build checklist (next step)

- [ ] Create the flow in a study Microsoft 365 environment.
- [ ] Test with synthetic messages only.
- [ ] Capture public-safe evidence per the screenshot policy.
- [ ] Record failures and adjustments here.
