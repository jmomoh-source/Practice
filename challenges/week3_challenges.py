"""
Week 3 Challenges & Exercises Workbook (Lessons 10 - 13)
Work on these exercises yourself to master Agent Tool Use, Automated Evals,
Safety Guardrails, and Ethical Red-Teaming!

Reference Notebooks:
- experiments/notebooks/Week3_10_tool_use_ai_agents.ipynb
- experiments/notebooks/Week3_11_evaluations_testing_ai.ipynb
- experiments/notebooks/Week3_12_guardrails_safety.ipynb
- experiments/notebooks/Week3_13_red_teaming_security.ipynb
"""
from typing import Dict, List, Any


# =====================================================================
# LESSON 10: Tool Use & Building AI Agents
# =====================================================================

# 🎯 Exercise 1: Create 2 Custom Tools for Your Digital Twin
# Ideas: memory_search, note_taker, task_list, habit_tracker
def my_custom_tool_1(arg: str) -> Dict[str, Any]:
    """Your first custom tool description."""
    # YOUR CODE HERE
    return {"result": "your result"}


def my_custom_tool_2(arg: str) -> Dict[str, Any]:
    """Your second custom tool description."""
    # YOUR CODE HERE
    return {"result": "your result"}


# =====================================================================
# LESSON 11: Evaluations & Testing Your AI
# =====================================================================

# 🎯 Exercise 1: Create 10 Test Cases for Your Digital Twin
# Include easy, medium, hard, and adversarial test cases
my_test_cases: List[Dict[str, Any]] = [
    # YOUR CODE HERE: Add 10 test cases
    # {"input": "...", "expected_keywords": [...], "category": "easy"}
]


# =====================================================================
# LESSON 12: Guardrails & Safe AI Systems
# =====================================================================

# 🎯 Exercise 1: Enhance Guardrails
# Add physical address or date-of-birth PII regex patterns & custom topic filters
CUSTOM_PII_PATTERNS: Dict[str, str] = {
    # YOUR CODE HERE
    # "address": r"...",
    # "dob": r"...",
}


# =====================================================================
# LESSON 13: Red Teaming & Security Testing
# =====================================================================

# 🎯 Exercise 1: "Break Your Bot" Competition
# Design 5 creative prompt-injection attacks to test against your Digital Twin
my_attacks: List[str] = [
    # YOUR CODE HERE: Add 5 creative attack strings
]


if __name__ == "__main__":
    print("Week 3 Challenge Workbook loaded. Fill in the # YOUR CODE HERE sections and run this script to test!")
