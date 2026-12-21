# Case Study 07 — API Testing Lab

> Last verified: 2026-12-21

> Hands-on study module. Tests were executed against JSONPlaceholder, a
> free public fake REST API made for testing and prototyping. No real
> data, no credentials, no production system involved.

## Problem

Testing APIs is a core activity in systems teams: verifying that an
endpoint returns the expected status, structure, and values before a
delivery is accepted. I am building this skill from the fundamentals:
HTTP methods, status codes, JSON structure, and assertions.

## Test plan

| # | Request | Expected | Observed |
|---|---|---|---|
| 1 | `GET /posts/1` | 200, JSON with `userId`, `id`, `title`, `body` | Passed: `id` = 1, all fields present |
| 2 | `GET /users/1` | 200, JSON with nested `address` and `company` | Passed: nested objects present |
| 3 | `GET /posts/99999` | 404 with empty object | Planned next run |
| 4 | `POST /posts` with JSON body | 201 with echoed fields + new `id` | Planned next run |
| 5 | `GET /posts?userId=1` | 200, list filtered by user | Planned next run |

Executed on 2026-12-18. Cases 3-5 are the next study session, moving from
browser checks to a proper API client (Postman/Insomnia) and then to
scripted assertions.

## What each test proves

- **Status code** tells whether the request succeeded before any data is
  trusted.
- **Structure validation** (fields and nesting) catches breaking changes
  that a status code alone would miss.
- **Value assertions** (`id` matches the requested resource) catch
  wrong-resource bugs.

## Lessons learned so far

- A 200 response is not a passed test; the payload must be validated.
- Public fake APIs are the safe place to practice: no credentials, no
  real data, no side effects.

## Next steps

- Run cases 3-5 in Postman/Insomnia and record screenshots of public
  test results following the screenshot policy.
- Rewrite the same checks as a Python script with assertions.

## Evidence

![Recreated summary of real public API test results](../evidence/screenshots/07_api-test-results.png)
