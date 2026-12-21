# Examples

Synthetic, runnable examples used by the case studies.

- `synthetic-inbox.json` — fictional inbox messages for triage tests.
- `sample-daily-digest.md` — fictional digest output.
- `python-triage-rule/` — Python replication of the triage rule
  (module 09) with unit tests.

Run the Python tests (Python 3.9+):

```bash
cd examples/python-triage-rule
python3 -m unittest test_triage -v
```
