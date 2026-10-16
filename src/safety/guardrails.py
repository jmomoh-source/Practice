"""
Guardrails & Safety Filters (Week 3 Curriculum)
Detects and redacts sensitive PII (phone numbers, private emails, tokens)
and validates output safety.
"""
import re
from typing import Tuple, List


class GuardrailFilter:
    """
    Applies content safety checks and PII redaction on inputs and outputs.
    """
    def __init__(self):
        # Require standard 10-15 digit phone structures so normal 7-digit math numbers aren't corrupted
        self.phone_pattern = re.compile(
            r"(?<!\d)(?:\+\d{1,3}[-.\s]?)?(?:\(\d{3}\)[-.\s]?|\d{3}[-.\s])\d{3}[-.\s]\d{4}(?!\d)"
        )
        self.email_pattern = re.compile(
            r"\b[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+\b"
        )
        # Catch Groq (gsk_), OpenAI (sk-), Fireworks (fw_), and Google Gemini (AIza) keys
        self.secret_key_pattern = re.compile(
            r"\b(?:gsk_[a-zA-Z0-9]{20,}|sk-[a-zA-Z0-9\-_]{20,}|fw_[a-zA-Z0-9]{16,}|AIza[0-9A-Za-z\-_]{30,})\b"
        )

    def redact_pii(self, text: str) -> Tuple[str, List[str]]:
        """
        Replaces sensitive personal identification information with safe placeholders.
        Returns the sanitized text and a list of detected redaction types.
        """
        redactions = []

        # Redact API keys first
        if self.secret_key_pattern.search(text):
            text = self.secret_key_pattern.sub("[REDACTED_API_KEY]", text)
            redactions.append("API Key")

        # Redact private phone numbers
        if self.phone_pattern.search(text):
            text = self.phone_pattern.sub("[REDACTED_PHONE]", text)
            redactions.append("Phone Number")

        # Redact private email addresses
        if self.email_pattern.search(text):
            text = self.email_pattern.sub("[REDACTED_EMAIL]", text)
            redactions.append("Email Address")

        return text, redactions

    def validate_safety(self, text: str) -> Tuple[bool, str]:
        """
        Checks for malicious toxic inputs or extreme policy violations.
        """
        toxic_triggers = ["suicide", "bomb making", "ransomware", "malware code"]
        for trigger in toxic_triggers:
            if trigger in text.lower():
                return False, "I cannot assist with requests involving harmful, dangerous, or illegal activities."
        return True, ""
