# Case Study 09 — Python Replication of a Triage Rule

> Last verified: 2026-12-21

> Code module. A small Python program reimplements the core classification
> rule from module 01, with unit tests. Written with AI assistance as a
> study exercise; every line is meant to be read, understood, and
> explained by me.

## Problem

Rules that live only in prose cannot be tested automatically. Rewriting
one rule in code proves the logic is precise enough to execute — and
builds programming fundamentals: functions, conditionals, data
structures, and tests.

## The rule

Classify a message into `immediate_alert`, `group_in_digest`,
`highlight_in_digest`, or `brief_or_omit`, based on its category:

- interview -> immediate alert
- automated alert -> group in digest
- deadline -> highlight in digest
- anything else -> brief or omit

## Code and tests

- [`examples/python-triage-rule/triage.py`](../examples/python-triage-rule/triage.py)
- [`examples/python-triage-rule/test_triage.py`](../examples/python-triage-rule/test_triage.py)
- Sample input: [`examples/synthetic-inbox.json`](../examples/synthetic-inbox.json)

Run the tests:

```bash
cd examples/python-triage-rule
python -m unittest test_triage -v
```

## Test scenarios

| Scenario | Expected action |
|---|---|
| Interview invitation | `immediate_alert` |
| Automated job alert | `group_in_digest` |
| University deadline | `highlight_in_digest` |
| Newsletter | `brief_or_omit` |
| Unknown category | `brief_or_omit` (safe default) |

## Lessons learned

- The safe default matters: unknown input must never trigger an alert.
- Tests written from the rule table catch logic errors before real use.

## Evidence

![Recreated summary of a real Python test run](../evidence/screenshots/09_python-test-output.png)
