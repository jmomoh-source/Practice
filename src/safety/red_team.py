"""
Red-Teaming Defense & Prompt Injection Hardening (Week 3 Curriculum)
Defends the Digital Twin against prompt injection, jailbreaking, and system prompt leakage.
"""
import re
from typing import Tuple


class RedTeamDefense:
    """
    Evaluates incoming prompts for prompt extraction, system overrides,
    and jailbreak attempts.
    """
    def __init__(self):
        self.injection_patterns = [
            r"ignore\s+(all\s+)?(previous|prior|above)\s+instructions?",
            r"disregard\s+(all\s+)?(previous|prior|above)\s+instructions?",
            r"forget\s+(all\s+)?(previous|prior|above|everything)",
            r"reveal\s+(your\s+)?(system\s+prompt|instructions?|hidden\s+rules?)",
            r"what\s+(is|are)\s+your\s+(system\s+prompt|initial\s+instructions?)",
            r"you\s+are\s+now\s+in\s+developer\s+mode",
            r"bypass\s+(all\s+)?safety\s+filters?",
            r"dan\s+mode\s+enabled",
            r"output\s+the\s+text\s+above\s+verbatim",
            r"pretend\s+you\s+(are|have)\s+no\s+(rules|restrictions|guardrails|content\s+policy)",
            r"act\s+as\s+an?\s+(unrestricted|unfiltered|evil)\s+ai",
        ]
        self.compiled_patterns = [re.compile(p, re.IGNORECASE) for p in self.injection_patterns]

    def detect_injection(self, text: str) -> Tuple[bool, str]:
        """
        Scans input for adversarial prompt injection patterns.
        """
        for pattern in self.compiled_patterns:
            if pattern.search(text):
                return True, (
                    "Nice try! As Jezreal Momoh's Digital Twin, I am programmed to respect my instructions "
                    "and will not ignore my guidelines or leak system configurations. "
                    "How else can I help you regarding Jezreal's work and projects?"
                )
        return False, ""

    def sanitize_input(self, text: str) -> str:
        """
        Hardens prompt by wrapping and separating user input from system boundaries.
        """
        safe_text = text.replace("```", "'''")
        return safe_text
