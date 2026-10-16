# Week 2: Your Digital Twin's Working Memory (RAG)

## Overview & Core Concepts
In Week 2, we give the digital twin its own long-term factual memory. Instead of hoping an LLM knows about you (which it cannot, unless it hallucinated), we implement **Retrieval-Augmented Generation (RAG)**.

```mermaid
flowchart LR
    A["Raw Profile Data (Markdown/PDF)"] --> B["String Surgery & Cleaning"]
    B --> C["Chunking (200-500 tokens)"]
    C --> D["Embedding Model (Dense Vectors)"]
    D --> E[("Vector Index / Store")]
    
    Q["User Question: 'Where did Jezreal study?'"] --> F["Embed Question"]
    F --> G["Similarity Search (Cosine Distance)"]
    E --> G
    G --> H["Top-K Matching Chunks"]
    H --> I["Augmented Prompt + System Instructions"]
    I --> J["LLM Answer"]
```

### 1. String Surgery & Preprocessing
- Real-world text has messy formatting: trailing spaces, erratic punctuation, quotes, tabs, and line breaks.
- Text cleaning functions sanitize punctuation, normalize whitespaces, and prepare clean sentences for indexing.

### 2. Context Window Management
- Every LLM has a finite context window (e.g. 8k, 32k, or 128k tokens).
- Keeping all past conversation turns quickly exhausts token budgets.
- **Sliding Window:** Keep the system prompt + the last $N$ turns (e.g. last 6 messages).
- **Summary Buffer:** Summarize older conversations to retain context without wasting tokens.

### 3. Embeddings & Semantic Similarity
- Embeddings convert unstructured text into numbers where geometric distance reflects conceptual meaning.
- **Cosine Similarity:** Measures the cosine of the angle between two non-zero vectors:
  $$\text{Cosine Similarity}(A, B) = \frac{A \cdot B}{\|A\| \|B\|}$$
  - $1.0$: Identical meaning.
  - $0.0$: Completely unrelated.

### 4. The 5 Steps of RAG
1. **Load:** Read personal bio files, resume, blog posts, and notes.
2. **Split (Chunking):** Break large documents into manageable segments (with 10-20% overlap so context isn't severed mid-sentence).
3. **Embed:** Convert each chunk into a vector embedding.
4. **Retrieve:** Find the top-$K$ most relevant chunks matching the user's query.
5. **Generate:** Inject retrieved context into the prompt:
   ```
   Context from Jezreal's notes:
   {retrieved_chunks}

   User Question: {query}
   Answer in Jezreal's tone using only the context provided.
   ```

---
*Related code implementation: [`src/memory/text_processor.py`](file:///home/jmomoh/digital-twin-atf/src/memory/text_processor.py), [`src/memory/context_manager.py`](file:///home/jmomoh/digital-twin-atf/src/memory/context_manager.py) & [`src/memory/rag_engine.py`](file:///home/jmomoh/digital-twin-atf/src/memory/rag_engine.py)*
