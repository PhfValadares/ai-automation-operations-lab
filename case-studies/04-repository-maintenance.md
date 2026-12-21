# Case Study 04 — Repository Maintenance

> Last verified: 2026-12-21

> Based on real maintenance performed on my public repositories in
> December 2026.

## Problem

Study projects accumulate inconsistencies: file names with typos, README
references to renamed folders, mixed languages, and notes that sound
unfinished. Each one is small; together they weaken the portfolio.

## Design

- Review the repository as a first-time visitor.
- List every inconsistency before changing anything.
- Apply renames and translations in clear, separate commits.
- Update every reference to renamed paths.
- Read the result back and verify: new names present, old names gone,
  content unchanged where it should be.
- Disclose study sources honestly in the README (e.g., a project built by
  following a video tutorial says so).

## Test scenarios

| Scenario | Expected result |
|---|---|
| File renamed | All README references updated; old name absent |
| Folder renamed | Tree diagram and links updated |
| Translation pass | Names, contents, and references in one language |
| Screenshot with original labels | Kept as-is; evidence is not edited |

## Lessons learned

- Verification is part of the task, not an optional extra.
- Evidence (screenshots, outputs) must never be cosmetically edited.

## Evidence

Public-page screenshots (checklist-approved, no private elements):

- [OSPF repository structure](../evidence/screenshots/04_ospf-repository-structure.png)
- [OSPF README overview](../evidence/screenshots/04_ospf-readme-overview.png)
- [SOC repository structure](../evidence/screenshots/04_soc-repository-structure.png)
- [SOC README overview](../evidence/screenshots/04_soc-readme-overview.png)
