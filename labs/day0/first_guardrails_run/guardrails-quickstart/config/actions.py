import re
from nemoguardrails.actions import action


@action(is_system_action=True)
async def check_pii_action(text: str) -> bool:
    """Return True if the text contains common PII patterns (email, SSN, phone)."""
    patterns = [
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",  # Email
        r"\b\d{3}-\d{2}-\d{4}\b",                                # SSN
        r"\b(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]\d{3}[-.\s]\d{4}\b" # Phone
    ]
    return any(re.search(pattern, text) for pattern in patterns)