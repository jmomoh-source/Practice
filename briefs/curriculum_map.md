# African Technology Forum: Digital Twin Curriculum Map

| Week | Module / Notebook | Topic | Code Layer in Project |
| :---: | :--- | :--- | :--- |
| **1** | `01_probability_neural_networks` | Probability, Softmax, Sigmoid, Loss | `src/core/client.py` |
| **1** | `02_llm_architecture_anatomy` | Tokenization, Embeddings, Vocab | `src/core/persona.py` |
| **1** | `03_transformer_attention` | Attention mechanism, Self-Attention | `src/core/persona.py` |
| **1** | `04_prompting_techniques` | System prompts, Few-shot, CoT | `src/core/persona.py` |
| **1** | `Universal_API_Components` | 5 blocks of LLM API, Groq/Llama | `src/core/client.py` |
| **2** | `06_string_surgery_text_processing` | Slicing, regex, cleaning, chunking | `src/memory/text_processor.py` |
| **2** | `07_context_window_management` | Token counting, sliding context window | `src/memory/context_manager.py` |
| **2** | `08_embeddings_deep_dive` | Word2Vec, GloVe, dense vector math | `src/memory/rag_engine.py` |
| **2** | `09_rag_101_retrieval_systems` | Vector search, cosine similarity, RAG | `src/memory/rag_engine.py` |
| **3** | `10_tool_use_ai_agents` | ReAct loop (Thought/Action/Obs) | `src/safety/agent_tools.py` |
| **3** | `11_evaluations_testing_ai` | Automated evals, hallucination checks | `tests/test_twin.py` |
| **3** | `12_guardrails_safety` | PII redaction, tone guardrails | `src/safety/guardrails.py` |
| **3** | `13_red_teaming_security` | Prompt injection defense, hardening | `src/safety/red_team.py` |
| **4** | `14_frontend_ui_streamlit` | Interactive web UI, session state | `app.py` |
| **4** | `15_deployment_hosting` | Hugging Face Spaces, secrets | `README.md`, `.env.example` |
| **4** | `16_pitching_storytelling` | Problem-Solution-Impact demo | `briefs/digital_twin_spec.md` |
| **4** | `17_mobile_reality_whatsapp` | Twilio WhatsApp API webhook | `whatsapp_bot.py` |
