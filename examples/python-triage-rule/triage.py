"""Inbox triage rule replication.

Classifies a message into the action the evening-digest workflow should
take. Synthetic categories only; no real mailbox data.
"""

ACTIONS = {
    "interview": "immediate_alert",
    "automated_alert": "group_in_digest",
    "deadline": "highlight_in_digest",
}

DEFAULT_ACTION = "brief_or_omit"


def classify(category: str) -> str:
    """Return the triage action for a message category.

    Unknown categories fall back to the safe default so that unexpected
    input never triggers an immediate alert.
    """
    return ACTIONS.get(category, DEFAULT_ACTION)


def triage(messages: list[dict]) -> list[dict]:
    """Attach the expected action to each message dict."""
    return [{**message, "action": classify(message["category"])}
            for message in messages]
