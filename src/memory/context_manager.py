"""
Context Window Management (Week 2 Curriculum)
Token estimation and sliding-window conversation memory.
"""
from typing import List, Dict


class ContextManager:
    """
    Manages the LLM context window to prevent exceeding model token limits.
    """
    def __init__(self, max_tokens: int = 4096, max_history_turns: int = 6):
        self.max_tokens = max_tokens
        self.max_history_turns = max_history_turns

    @staticmethod
    def estimate_tokens(text: str) -> int:
        """
        Approximates token count using standard heuristic (~4 characters per token).
        """
        if not text:
            return 0
        return max(1, len(text) // 4)

    def trim_history(
        self,
        system_prompt: str,
        history: List[Dict[str, str]],
        new_user_message: str
    ) -> List[Dict[str, str]]:
        """
        Assembles messages while enforcing sliding window turns and token boundaries.
        """
        messages = [{"role": "system", "content": system_prompt}]
        
        # Take the most recent turns (sliding window)
        recent_history = history[- (self.max_history_turns * 2) :] if history else []
        
        total_tokens = self.estimate_tokens(system_prompt) + self.estimate_tokens(new_user_message)
        
        # Add messages from newest to oldest up to budget
        budget_messages = []
        for msg in reversed(recent_history):
            msg_tokens = self.estimate_tokens(msg["content"])
            if total_tokens + msg_tokens > self.max_tokens:
                break
            budget_messages.append(msg)
            total_tokens += msg_tokens
            
        budget_messages.reverse()
        messages.extend(budget_messages)
        messages.append({"role": "user", "content": new_user_message})
        
        return messages
