"""
Week 2 Challenges & Exercises Workbook (Lessons 06 - 09)
Work on these exercises yourself to master String Surgery, Context Windows,
Vector Embeddings, and RAG Retrieval Systems!

Reference Notebooks:
- experiments/notebooks/Week2_06_string_surgery_text_processing.ipynb
- experiments/notebooks/Week2_07_context_window_management.ipynb
- experiments/notebooks/Week2_08_embeddings_deep_dive.ipynb
- experiments/notebooks/Week2_09_rag_101_retrieval_systems.ipynb
"""
from typing import Dict, List, Any


# =====================================================================
# LESSON 06: String Surgery & Text Processing
# =====================================================================

# 🎯 Exercise 1.1 (Easy): String Extraction
log_entry = "2026-01-13 14:30:00 | USER_123 | Activity: Running | Duration: 45min"
# YOUR CODE HERE: Extract timestamp, user_id, activity, and duration


# 🎯 Exercise 1.2 (Easy): Text Cleaning Pipeline
def clean_text_exercise(text: str, remove_stopwords: bool = True) -> str:
    """
    Clean text for digital twin processing:
    1. Convert to lowercase
    2. Remove extra whitespace
    3. Remove special characters (keep letters, numbers, basic punctuation)
    4. Optionally remove common stopwords
    """
    # YOUR CODE HERE
    pass


# 🎯 Exercise 2.1 (Intermediate): Build a Personal Data Extractor
def extract_profile_data(text: str) -> Dict[str, Any]:
    """
    Extract structured data from user text using regex:
    - emails, urls, dates, times, durations, hashtags
    """
    # YOUR CODE HERE
    pass


# 🎯 Exercise 3.1 (Advanced) & 🏆 Challenge Project: Configurable Chunking System
class ChunkingSystem:
    """
    Flexible chunking system for RAG preparation.
    Supports strategies: 'sentence', 'word', 'paragraph', 'smart'.
    """
    def __init__(self, strategy: str = "smart"):
        self.strategy = strategy
        self.chunks: List[Dict[str, Any]] = []

    def chunk(self, text: str, **kwargs) -> List[Dict[str, Any]]:
        # YOUR CODE HERE
        pass

    def add_metadata(self, chunks: List[Dict[str, Any]], source: str = "") -> List[Dict[str, Any]]:
        # YOUR CODE HERE
        pass

    def validate_chunks(self, chunks: List[Dict[str, Any]]) -> Dict[str, Any]:
        # YOUR CODE HERE
        pass


# =====================================================================
# LESSON 07, 08 & 09: Context Windows, Embeddings & RAG
# =====================================================================

class ProductionRAGChallenge:
    """
    🏆 Week 2 Capstone Challenge:
    Implement your own Load -> Split -> Embed -> Retrieve -> Answer pipeline.
    """
    def __init__(self):
        # YOUR CODE HERE
        pass


if __name__ == "__main__":
    print("Week 2 Challenge Workbook loaded. Fill in the # YOUR CODE HERE sections and run this script to test!")
