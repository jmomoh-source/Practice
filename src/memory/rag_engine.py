"""
RAG Engine: Retrieval-Augmented Generation (Week 2 Curriculum)
Indexes personal profile documents and retrieves relevant context chunks via semantic similarity.
"""
import os
import re
import math
import glob
from collections import Counter
from typing import List, Dict, Any, Tuple
from src.memory.text_processor import chunk_text

STOPWORDS = {
    "the", "is", "are", "was", "were", "be", "been", "being",
    "what", "who", "how", "when", "where", "why", "which",
    "can", "could", "would", "should", "will", "do", "does", "did",
    "you", "your", "yours", "me", "my", "mine", "he", "his", "him", "she", "her",
    "it", "its", "we", "our", "they", "their", "them",
    "for", "and", "or", "but", "in", "on", "at", "to", "of", "from", "with", "by", "as",
    "about", "into", "through", "during", "before", "after", "above", "below",
    "this", "that", "these", "those", "an", "some", "any", "tell", "please",
}


class RAGEngine:
    """
    In-memory Vector & Semantic Retrieval Engine.
    Uses TF-IDF vectorization and cosine similarity for lightweight, deterministic,
    dependency-free retrieval over personal documents.
    """
    def __init__(self, data_dir: str = "data/me"):
        self.data_dir = data_dir
        self.chunks: List[Dict[str, Any]] = []
        self.vocabulary: Dict[str, int] = {}
        self.idf: Dict[str, float] = {}
        self.chunk_vectors: List[Dict[int, float]] = []
        self.is_indexed = False

    def load_and_index(self):
        """
        Loads all markdown and text files from data directory and indexes them.
        """
        self.chunks = []
        files = sorted(glob.glob(os.path.join(self.data_dir, "**/*.*"), recursive=True))
        
        for file_path in files:
            if not file_path.endswith((".md", ".txt")):
                continue
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                file_chunks = chunk_text(content, chunk_size=200, overlap=30)
                for idx, chunk in enumerate(file_chunks):
                    self.chunks.append({
                        "file": os.path.basename(file_path),
                        "chunk_id": idx,
                        "text": chunk
                    })
            except Exception as e:
                print(f"[RAGEngine] Error reading {file_path}: {e}")

        self._build_vector_index()
        self.is_indexed = True

    def _tokenize(self, text: str) -> List[str]:
        words = re.findall(r"[a-z0-9]+", text.lower())
        return [w for w in words if len(w) > 1 and w not in STOPWORDS]

    def _build_vector_index(self):
        """
        Builds term-frequency and inverse-document-frequency vectors.
        """
        if not self.chunks:
            return

        doc_count = len(self.chunks)
        df = Counter()
        tokenized_docs = []

        for item in self.chunks:
            tokens = set(self._tokenize(item["text"]))
            tokenized_docs.append(self._tokenize(item["text"]))
            for t in tokens:
                df[t] += 1

        # Build vocabulary & IDF
        self.vocabulary = {term: idx for idx, term in enumerate(df.keys())}
        self.idf = {
            term: math.log((1 + doc_count) / (1 + count)) + 1.0
            for term, count in df.items()
        }

        # Calculate TF-IDF for all chunks
        self.chunk_vectors = []
        for tokens in tokenized_docs:
            vec = self._vectorize(tokens)
            self.chunk_vectors.append(vec)

    def _vectorize(self, tokens: List[str]) -> Dict[int, float]:
        tf = Counter(tokens)
        vec = {}
        norm_sq = 0.0
        for token, count in tf.items():
            if token in self.vocabulary:
                idx = self.vocabulary[token]
                val = count * self.idf.get(token, 1.0)
                vec[idx] = val
                norm_sq += val * val
        norm = math.sqrt(norm_sq) or 1.0
        return {idx: val / norm for idx, val in vec.items()}

    def _cosine_similarity(self, vec_a: Dict[int, float], vec_b: Dict[int, float]) -> float:
        score = 0.0
        # Dot product
        for idx, val in vec_a.items():
            if idx in vec_b:
                score += val * vec_b[idx]
        return score

    def retrieve(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """
        Retrieves the top-k most semantically relevant chunks for a query.
        """
        if not self.is_indexed:
            self.load_and_index()

        if not self.chunks:
            return []

        query_tokens = self._tokenize(query)
        query_vec = self._vectorize(query_tokens)

        scored = []
        for idx, chunk_vec in enumerate(self.chunk_vectors):
            sim = self._cosine_similarity(query_vec, chunk_vec)
            if sim > 0.05:  # Relevance threshold
                scored.append((sim, self.chunks[idx]))

        scored.sort(key=lambda x: x[0], reverse=True)
        return [{"score": s, **c} for s, c in scored[:top_k]]

    def get_formatted_context(self, query: str, top_k: int = 3) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Returns formatted context string ready for LLM prompt injection,
        along with chunk metadata.
        """
        results = self.retrieve(query, top_k=top_k)
        if not results:
            return "", []

        context_lines = []
        for r in results:
            context_lines.append(f"[{r['file']}]: {r['text']}")
        return "\n\n".join(context_lines), results
