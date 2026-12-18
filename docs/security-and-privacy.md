# Security and Privacy

This repository is public evidence of automation design. It is built so
that nothing personal can be extracted from it.

## Never published

- Credentials, passwords, tokens, API keys, verification codes, session
  cookies, or recovery links.
- Real e-mail addresses, phone numbers, home address, document numbers,
  or financial data — mine or anyone else's.
- Real inbox content, calendar details, chat transcripts, or screenshots
  of private accounts.
- Internal information from employers, universities, or public agencies:
  no internal system names beyond what is publicly documented, no
  non-public processes, no third-party names.
- Precise routines that reveal when I am home, away, or asleep. Schedules
  are described in general terms only.

## Data rules

1. **Synthetic by default.** Examples use fictional people, companies, and
   messages. Real outputs are recreated with invented data, never copied.
2. **Anonymize before writing.** If a real workflow is described, names,
   organizations, dates, and identifiers are generalized first.
3. **Least disclosure.** Each case study shows the design and the rules —
   the minimum needed to prove the work — not the underlying private data.
4. **Human approval gate.** No external message, purchase, or irreversible
   action is ever taken by an automation without explicit human approval.
5. **AI disclosure.** AI assistance is stated openly; decisions,
   validation, and final review are human.

## Screenshot policy

Screenshots are powerful evidence and the easiest way to leak data.
Therefore:

- Prefer diagrams, tables, and synthetic recreations over real screenshots.
- A screenshot may only be published if it shows a public page or a fully
  synthetic demo environment.
- Before publishing any image: crop to the minimum area, cover sensitive
  fields with solid opaque blocks (never blur — blur can be reversed),
  strip file metadata (EXIF), and re-read the image at full zoom.
- Never screenshot: inboxes, calendars, chats, account settings, security
  pages, tokens, or anything showing notifications from other apps.

See [screenshot policy](screenshot-policy.md) for the full checklist.

## Repository hygiene

- `.gitignore` blocks environment files, keys, and local data folders.
- A secret scan runs before every publication; a single match stops it.
- If a secret is ever committed by mistake: revoke/rotate it first, then
  rewrite history — deleting the file in a new commit is not enough,
  because Git history keeps it.
- Commit author e-mail uses GitHub's no-reply address.

## If you find something that should not be here

Open an issue without quoting the sensitive content, and it will be
removed and history rewritten.
