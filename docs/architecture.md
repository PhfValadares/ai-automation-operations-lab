# Architecture

The lab is organized as small, independent workflows that share three
principles:

1. **Human in control** — external messages and irreversible actions always
   require explicit human approval.
2. **Written rules** — priorities, schedules, and selection criteria are
   documented, dated, and changed deliberately.
3. **Read-back verification** — after any change, the result is checked
   against the intended outcome before it is reported as done.

```mermaid
flowchart LR
    A[Inputs: e-mail, calendar, web, repositories] --> B[Rules and priorities]
    B --> C{Urgent or routine?}
    C -- Urgent --> D[Immediate alert]
    C -- Routine --> E[Scheduled digest / tracking]
    D --> F[Human decision]
    E --> F
    F --> G[Action with approval]
    G --> H[Verification and log]
```
