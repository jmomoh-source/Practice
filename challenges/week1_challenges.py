"""
Week 1 Challenges & Exercises Workbook (Lessons 01 - 05)
Work on these exercises yourself to master Probability, Tokenization,
Attention, Prompt Engineering, and the 5 Universal API Components!

Reference Notebooks:
- experiments/notebooks/01_probability_neural_networks.ipynb
- experiments/notebooks/02_llm_architecture_anatomy.ipynb
- experiments/notebooks/03_transformer_attention.ipynb
- experiments/notebooks/04_prompting_techniques.ipynb
- experiments/notebooks/Universal_API_Components.ipynb
"""
from typing import Dict, List, Any
import numpy as np


# =====================================================================
# LESSON 01: Probability & Neural Networks
# =====================================================================

# 🎯 Exercise 1.1 (Easy): Understanding Probabilities
# 0=Sleep, 1=Work/Study, 2=Exercise, 3=Social, 4=Leisure
# YOUR CODE HERE: Replace with your own 14-slot daily routine sequence
my_activities: List[int] = [0, 1, 1, 1, 1, 1, 2, 0, 1, 1, 1, 1, 1, 4]


# 🎯 Exercise 1.2 (Intermediate): Markov Chain Prediction
def predict_next_activity(current_activity: int, conditional_probs: Dict[int, Dict[int, float]]) -> int:
    """
    Predict the most likely next activity given the current activity
    and a conditional probability matrix P(next | current).
    """
    # YOUR CODE HERE
    pass


# 🎯 Exercise 2.2 (Intermediate): Digital Twin Feature Normalization
def normalize_input(day: float, time: float, weather: float, mood: float) -> np.ndarray:
    """
    Scale inputs to 0-1 range:
    - day: 1-7
    - time: 0-24
    - weather: 0-1
    - mood: 0-1
    """
    # YOUR CODE HERE
    return np.array([[day / 7.0, time / 24.0, weather, mood]])


# 🏆 Week 1.1 Challenge: Generate Realistic Training Data
def generate_realistic_data(n_samples: int = 500):
    """
    Generate realistic training data for your digital twin predictor:
    - Social activity higher on weekends
    - Evening > morning
    - Good weather and mood increase probability
    """
    # YOUR CHALLENGE PROJECT CODE HERE
    pass


# =====================================================================
# LESSON 02: LLM Architecture & Anatomy
# =====================================================================

# 🎯 Exercise 1.1 (Easy): Personal Tokenization
my_description = """
Write your 3-4 sentence personal description here...
"""


# 🎯 Exercise 3.2 (Advanced): Build a Mini Language Model
class MiniLanguageModel:
    """
    Simple N-gram language model for next-word prediction.
    """
    def __init__(self):
        self.transitions: Dict[str, Dict[str, int]] = {}

    def train(self, text: str) -> None:
        # YOUR CODE HERE
        pass

    def predict_next_word(self, current_word: str) -> str:
        # YOUR CODE HERE
        pass


# =====================================================================
# LESSON 03: Transformer & Attention
# =====================================================================

# 🎯 Exercise 1.1 (Intermediate): Visualize Attention
def visualize_attention(scores: np.ndarray, words: List[str]) -> None:
    """
    Plot an attention heatmap for the given word sequence.
    """
    # YOUR CODE HERE
    pass


# =====================================================================
# LESSON 04: Prompt Engineering
# =====================================================================

# 🎯 Exercise 1.1 (Easy): Design Your Digital Twin Prompts
my_prompts: List[Dict[str, str]] = [
    # YOUR CODE HERE: Add your zero-shot, few-shot, and CoT prompts
]


if __name__ == "__main__":
    print("Week 1 Challenge Workbook loaded. Fill in the # YOUR CODE HERE sections and run this script to test!")
