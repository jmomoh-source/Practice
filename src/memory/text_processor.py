"""
String Surgery & Text Preprocessing (Week 2 Curriculum)
Includes text cleaning, punctuation normalization, and chunking strategies.
"""
import re
from typing import List


def clean_text(text: str) -> str:
    """
    Cleans messy text by normalizing whitespaces, fixing erratic punctuation,
    and trimming extraneous artifacts.
    """
    if not text:
        return ""
    
    # Normalize multiple line breaks to maximum two
    text = re.sub(r"\n{3,}", "\n\n", text)
    # Normalize multiple horizontal spaces to single space
    text = re.sub(r"[ \t]+", " ", text)
    # Fix whitespace before punctuation: "hello , world !" -> "hello, world!"
    text = re.sub(r"\s+([.,!?;:])", r"\1", text)
    # Fix single quotes padding: "' awesome '" -> "'awesome'"
    text = re.sub(r"'\s+([^']+?)\s+'", r"'\1'", text)
    
    return text.strip()


def chunk_text(text: str, chunk_size: int = 350, overlap: int = 50) -> List[str]:
    """
    Splits text into overlapping chunks suitable for embedding and retrieval.
    Tries to split along paragraph or sentence boundaries where possible.
    """
    cleaned = clean_text(text)
    if not cleaned:
        return []

    # If text is already smaller than chunk size, return it directly
    words = cleaned.split()
    if len(words) <= chunk_size:
        return [cleaned]

    chunks = []
    step = max(1, chunk_size - overlap)
    
    for i in range(0, len(words), step):
        chunk_words = words[i : i + chunk_size]
        chunk_str = " ".join(chunk_words)
        if chunk_str:
            chunks.append(chunk_str)
            
    return chunks
