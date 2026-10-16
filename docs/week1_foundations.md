# Week 1: LLM Foundations for Digital Twins

## Overview & Core Concepts
In Week 1, we learn the core mechanics of how Large Language Models generate text, how probability governs their predictions, and how to interact with modern LLMs programmatically via APIs.

### 1. Probability & Neural Networks
- **Tokens as Outcomes:** Language models do not think in complete sentences; they calculate the conditional probability distribution over a vocabulary of tokens:
  $$P(w_{t} \mid w_{1}, w_{2}, \dots, w_{t-1})$$
- **Logits & Softmax:** Raw neural network output numbers (logits) are converted into probabilities using the Softmax function:
  $$\text{Softmax}(z_i) = \frac{e^{z_i}}{\sum_{j} e^{z_j}}$$
- **Sampling Temperature:** Controls the randomness of outputs:
  - `temperature = 0.0`: Greedy sampling (deterministic, best for factual RAG).
  - `temperature = 0.7`: Balanced creativity (standard for conversational personas).
  - `temperature = 1.0+`: Highly creative, higher variance.

### 2. Transformer Anatomy & Self-Attention
- **Tokens & Embeddings:** Words and sub-words are mapped to high-dimensional vectors representing semantic coordinates.
- **Self-Attention Mechanism:** Allows the model to weigh the importance of different words in context (e.g. knowing what "it" refers to in "The animal didn't cross the street because it was too tired").

### 3. Prompt Engineering
- **System Prompt:** Sets the persona, tone, rules, and guardrails.
- **User Prompt:** The incoming question or dialogue.
- **Few-Shot Prompting:** Giving 1-3 examples within the prompt to enforce exact output format.
- **Chain of Thought (CoT):** Asking the model to "think step-by-step" before generating its final answer.

### 4. The 5 Universal Building Blocks of an LLM API Call
1. **Endpoint / Provider:** (Groq, OpenAI, Gemini)
2. **Model Identifier:** (e.g., `llama-3.3-70b-versatile`, `gpt-4o-mini`)
3. **Messages Array:** Standard role-based conversation history (`system`, `user`, `assistant`).
4. **Hyperparameters:** `temperature`, `max_tokens`, `top_p`.
5. **Response Extraction:** Parsing `response.choices[0].message.content`.

---
*Related code implementation: [`src/core/client.py`](file:///home/jmomoh/digital-twin-atf/src/core/client.py) & [`src/core/persona.py`](file:///home/jmomoh/digital-twin-atf/src/core/persona.py)*
