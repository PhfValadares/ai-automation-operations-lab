# Reproduce It Yourself

You do not need my exact tools to rebuild these workflows. You need an AI
assistant that can read the inputs you authorize, follow written rules,
and report back — plus the discipline to validate what it does.

## Step 0 — Safety first

1. Decide what the assistant may read (for example, one mailbox) and what
   it must never do without your approval (send messages, spend money,
   delete anything).
2. Never paste passwords, tokens, or verification codes into a chat.
   Use the provider's official connection flow.
3. Read [security and privacy](../docs/security-and-privacy.md) before
   publishing anything about your setup.

## Step 1 — Write your rules before automating

For each workflow, write down:

- **Trigger**: when it runs (schedule, new message, deadline).
- **Priorities**: what interrupts you vs. what waits for a digest.
- **Output format**: alert, daily digest, tracking entry, draft.
- **Approval gates**: what needs your explicit OK.
- **Stop conditions**: when the automation must stay silent or ask.

Use the [rules template](../templates/automation-rules-template.md).

## Step 2 — Start with inbox triage (module 01)

1. List your message categories (interviews, deadlines, alerts,
   newsletters) and rank them.
2. Choose one digest time and a separate urgent-alert rule.
3. Run it for a week; log every false alarm and every miss.
4. Adjust the rules in writing, with dates. That log becomes your
   evidence.

## Step 3 — Add tracking (module 02)

1. For every commitment, record: what, expected date, next check date.
2. Schedule the check; prepare follow-ups as drafts only.
3. Close the item when the outcome is known — never guess it.

## Step 4 — Add the news briefing (module 06)

1. Pick at most six priority topics.
2. Cap the output at three stories, selected by an impact rubric.
3. Require source name, link, and publication-date check for each story.

## Step 5 — Document like a case study

Copy the [case-study template](../templates/case-study-template.md) and
fill in: problem, diagram, rules, test table with synthetic scenarios,
failure cases, lessons learned. Publish only synthetic examples.

## Step 6 — Review weekly

- What interrupted you unnecessarily? Tighten the urgent rule.
- What did you miss? Loosen it — deliberately, in writing.
- What rule changed? Date it. The change history is part of the proof.
