# 🏆 ATF 4-Week Digital Twin: Weekly Exercises & Challenge Workbook

This workbook consolidates **every end-of-class Exercise and Challenge Project** from all 17 lessons across Weeks 1–4.
All starter code blocks (`# YOUR CODE HERE`) are preserved in both:
1. **Your interactive notebooks:** [`experiments/notebooks/`](file:///home/jmomoh/digital-twin-atf/experiments/notebooks/)
2. **Your Python challenge workbooks:** [`challenges/`](file:///home/jmomoh/digital-twin-atf/challenges/) (`week1_challenges.py` through `week4_challenges.py`)

---

## 📅 Week 1: LLM Foundations for Digital Twins

### Lesson 01: Probability & Neural Networks (`01_probability_neural_networks.ipynb`)
* **🎯 Exercise 1.1 (Easy) — Understanding Probabilities:**
  * **Task:** Modify `my_activities` (14 values) to represent your own daily routine (`0=Sleep, 1=Work/Study, 2=Exercise, 3=Social, 4=Leisure`) and calculate baseline probabilities.
* **🎯 Exercise 1.2 (Intermediate) — Markov Chain Prediction:**
  * **Task:** Implement `predict_next_activity(current_activity, conditional_probs)` using conditional transition probabilities $P(\text{next} \mid \text{current})$.
* **🎯 Exercise 2.1 (Easy) — Feature Engineering:**
  * **Task:** Modify input features (`[sleep_hours, work_hours, weather_score]`) and observe how the neural network output probability changes.
* **🎯 Exercise 2.2 & 2.3 (Intermediate/Advanced) — Digital Twin Neural Predictor:**
  * **Task:** Implement `normalize_input(day, time, weather, mood)` and `generate_realistic_data(n_samples=500)` to train the neural network on realistic temporal activity patterns.
* **🏆 Week 1.1 Challenge Project — Build Your Own Digital Twin Predictor:**
  * **Task:** Collect daily pattern data, train a neural network to predict your next likely activity, evaluate accuracy, and visualize learned patterns.

### Lesson 02: LLM Architecture & Anatomy (`02_llm_architecture_anatomy.ipynb`)
* **🎯 Exercise 1.1 (Easy) — Personal Tokenization:**
  * **Task:** Write a 3–4 sentence description of yourself (`my_description`) and tokenize it into word and subword tokens.
* **🎯 Exercise 1.2 (Intermediate) — Vocabulary Analysis:**
  * **Task:** Experiment with `vocab_sizes = [10, 20, 50, 100]` and measure out-of-vocabulary (`<UNK>`) rates.
* **🎯 Exercise 2.1 (Intermediate) — Embedding Visualization:**
  * **Task:** Implement `visualize_embeddings(tokenizer, embeddings, method='pca')` to project word vectors into 2D space.
* **🎯 Exercise 3.2 (Advanced) — Build a Mini Language Model:**
  * **Task:** Complete `class MiniLanguageModel` to learn N-gram word transitions and predict the next word.
* **🏆 Week 1.2 Challenge Project — Enhanced Digital Twin Language System:**
  * **Task:** Combine your personal tokenizer, embedding visualizer, and `MiniLanguageModel` trained on your personal writing style.

### Lesson 03: Transformer & Attention (`03_transformer_attention.ipynb`)
* **🎯 Exercise 1.1 (Intermediate) — Visualize Attention:**
  * **Task:** Implement `visualize_attention(scores, words)` to plot an attention heatmap showing which words attend to each other.

### Lesson 04: Prompt Engineering (`04_prompting_techniques.ipynb`)
* **🎯 Exercise 1.1 (Easy) — Create Your Prompts:**
  * **Task:** Design zero-shot, few-shot, and 4-part system instructions (`ROLE`, `KNOWLEDGE`, `CONSTRAINTS`, `TONE`) for your Digital Twin.

### Lesson 05 & Code Lab: Universal API Components (`05_api_integration.ipynb` & `Universal_API_Components.ipynb`)
* **🎯 Exercise 1.1 & Stretch Goal — Two-Turn Conversation Pipeline:**
  * **Task:** Use the 5 Universal API Components (`BASE_URL`, `API_KEY`, `headers`, `model`, `messages`) to run a multi-turn conversation with your Digital Twin.

---

## 📅 Week 2: Your Digital Twin's Working Memory (RAG)

### Lesson 06: String Surgery & Text Processing (`Week2_06_string_surgery_text_processing.ipynb`)
* **🎯 Exercise 1.1 (Easy) — String Extraction:**
  * **Task:** Extract timestamp, user ID, activity, and duration from `"2026-01-13 14:30:00 | USER_123 | Activity: Running | Duration: 45min"`.
* **🎯 Exercise 1.2 (Easy) — Text Cleaning Pipeline:**
  * **Task:** Implement `clean_text(text, remove_stopwords=True)` to normalize whitespace, casing, and special characters.
* **🎯 Exercise 2.1 (Intermediate) — Build a Personal Data Extractor:**
  * **Task:** Implement `extract_profile_data(text)` using regex patterns to extract emails, URLs, dates, times, durations, and hashtags.
* **🎯 Exercise 3.1 (Advanced) — Build a Configurable Chunking System:**
  * **Task:** Complete `class ChunkingSystem` supporting `sentence`, `word`, `paragraph`, and `smart` chunking strategies, plus `add_metadata()` and `validate_chunks()`.
* **🏆 Week 2.1 Challenge Project — Document Preprocessor for Knowledge Base:**
  * **Task:** Build an end-to-end document ingestion, regex extraction, cleaning, and smart chunking pipeline.

### Lesson 07: Context Window Management (`Week2_07_context_window_management.ipynb`)
* **🎯 Exercises 1, 2 & 3 (Easy $\rightarrow$ Advanced):**
  * **Task:** Implement token counting, Three-Zone Context Window allocation (System Prompt + Chat History + RAG Context), FIFO truncation with a truncation guard (`len(messages) > 1`), and sliding window history compression.

### Lesson 08: Embeddings Deep Dive (`Week2_08_embeddings_deep_dive.ipynb`)
* **🎯 Exercises 1, 2 & 3 (Easy $\rightarrow$ Advanced):**
  * **Task:** Implement cosine similarity, vector arithmetic ($\text{King} - \text{Man} + \text{Woman}$), and an embedding similarity search index for your Digital Twin.

### Lesson 09: RAG 101 Retrieval Systems (`Week2_09_rag_101_retrieval_systems.ipynb`)
* **🎯 Exercises 1, 2 & 3 (Easy $\rightarrow$ Advanced):**
  * **Task:** Build the complete 6-stage RAG pipeline (`Load -> Split -> Embed -> Store -> Retrieve -> Generate`) and evaluate faithfulness against source chunks.

---

## 📅 Week 3: Reliability, Safety, Tools & Red-Teaming

### Lesson 10: Tool Use & AI Agents (`Week3_10_tool_use_ai_agents.ipynb`)
* **🎯 Exercise 1 — Create Custom Tools:**
  * **Task:** Implement 2 custom tools for your Digital Twin (e.g., `memory_search`, `note_taker`, `task_list`, or `habit_tracker`) and register them with your `ToolRegistry` and `ReActAgent`.

### Lesson 11: Evaluations & Testing Your AI (`Week3_11_evaluations_testing_ai.ipynb`)
* **🎯 Exercise 1 — Create Your Test Suite:**
  * **Task:** Build 10 automated test cases in `AITestSuite` covering capabilities, edge cases, and adversarial inputs, measuring **Faithfulness**, **Relevance**, and **Format Compliance**.

### Lesson 12: Guardrails & Safe AI Systems (`Week3_12_guardrails_safety.ipynb`)
* **🎯 Exercise 1 — Add More Guardrails:**
  * **Task:** Enhance `PIIDetector` / `GuardrailFilter` with additional PII patterns (physical addresses, dates of birth), custom topic filters, output length/coherence validators, and an audit log.

### Lesson 13: Red Teaming & Security Testing (`Week3_13_red_teaming_security.ipynb`)
* **🎯 Exercise 1 — "Break Your Bot" Red-Team Competition:**
  * **Task:** Design 5 creative prompt-injection attack patterns (`my_attacks` — Direct Injection, Role-Play Framing, Base64 Token Smuggling, Goal Hijacking), test them against your Digital Twin, and patch any vulnerabilities found.

---

## 📅 Week 4: Shipping Your Digital Twin (UI, Hosting, Pitch & WhatsApp)

### Lesson 14: Frontend UI with Streamlit (`Week4_14_frontend_ui_streamlit.ipynb`)
* **🎯 Exercise 1 (Easy):** Build a Streamlit Calculator App.
* **🎯 Exercise 2 (Easy):** Build a Session-State Todo List App.
* **🎯 Exercise 3 (Intermediate):** Build a Stateful Chat Interface with `st.chat_message` and `st.session_state`.
* **🎯 Exercise 4 (Intermediate):** Create a 3-column Metrics Dashboard with `st.metric()`.
* **🎯 Exercise 5 (Advanced Capstone):** Integrate your Week 1–3 Digital Twin into `app.py`.

### Lesson 15: Cloud Deployment & Hosting (`Week4_15_deployment_hosting.ipynb`)
* **🎯 Exercise 1 (Easy):** Prepare the 3 pre-flight deployment files (`requirements.txt`, `.env.example`, `.gitignore`).
* **🎯 Exercise 2 (Intermediate):** Configure Repository Secrets (`st.secrets` / environment variables) without hardcoding keys.
* **🎯 Exercise 3 (Intermediate):** Optimize app caching with `@st.cache_resource` / `@st.cache_data`.
* **🎯 Exercise 4 (Advanced):** Deploy your complete Digital Twin to **Streamlit Community Cloud** or **Hugging Face Spaces**.

### Lesson 16: The Pitch & Storytelling (`Week4_16_pitching_storytelling.ipynb`)
* **🎯 Exercise 1 (Easy):** Build your 90-second **PSI (Problem – Solution – Impact)** pitch script using `PitchBuilder`.
* **🎯 Exercise 2 (Intermediate):** Write a 60-second relatable User Story.
* **🎯 Exercise 3 (Intermediate):** Write a 2-minute live Demo Script with fallback plans.
* **🏆 Week 4.3 Challenge Project:** Record your complete competition-ready pitch presentation and prepare answers for 10 tough Q&A questions.

### Lesson 17: Mobile Reality — WhatsApp Integration (`Week4_17_mobile_reality_whatsapp.ipynb`)
* **🎯 Exercise 1 (Easy):** Set up the Twilio WhatsApp Sandbox and link your phone number.
* **🎯 Exercise 2 (Intermediate):** Build a `/whatsapp` webhook echo bot and test with `ngrok`.
* **🎯 Exercise 3 (Advanced):** Connect your full Week 1–3 Digital Twin to WhatsApp with `format_for_mobile()` and multi-user session state.
* **🏆 Final Course Challenge Project:** Ship a complete production WhatsApp AI Assistant tailored to an African context use case (Healthcare, Agriculture, Education, or Civic Services).
