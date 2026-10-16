# 🤖 African Technology Forum (ATF): Digital Twin Capstone

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B.svg)](https://streamlit.io)
[![Groq LPU](https://img.shields.io/badge/Inference-Groq_LPU-F55036.svg)](https://console.groq.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A unified, production-grade AI Digital Twin created as the capstone project for the **African Technology Forum (ATF)** 4-Week Course:
> ***"Building LLM-based AI Applications: Build your digital twin in 4-Weeks"***

This repository brings together all weekly code labs, architectural layers, comprehensive documentation, and glossaries into a single, cohesive, interactive application.

---

## 🗺️ The 4-Week Journey at a Glance

```mermaid
flowchart LR
    W1["Week 1: Core LLM\n• Probability\n• Universal API\n• Persona System Prompt"]
    W2["Week 2: Memory & RAG\n• String Surgery\n• Sliding Context Window\n• Semantic Vector Search"]
    W3["Week 3: Reliability & Safety\n• Agent Tools (ReAct)\n• Guardrails (PII)\n• Red-Team Defense"]
    W4["Week 4: Shipping & UI\n• Streamlit Web App\n• Hugging Face Spaces\n• WhatsApp Webhook"]

    W1 --> W2 --> W3 --> W4
```

| Week | Phase | Key Architectural Layer | Notebooks & Docs |
| :---: | :--- | :--- | :--- |
| **Week 1** | **Foundations & Core** | Universal LLM Client (`src/core/client.py`), Persona Prompt (`src/core/persona.py`) | [Week 1 Guide](docs/week1_foundations.md) |
| **Week 2** | **Working Memory** | Text Cleaner (`src/memory/text_processor.py`), Context Manager (`src/memory/context_manager.py`), RAG Engine (`src/memory/rag_engine.py`) | [Week 2 Guide](docs/week2_memory_rag.md) |
| **Week 3** | **Reliability & Safety** | Tool Registry & ReAct Loop (`src/safety/agent_tools.py`), Guardrails (`src/safety/guardrails.py`), Red-Team Defense (`src/safety/red_team.py`) | [Week 3 Guide](docs/week3_safety_agents.md) |
| **Week 4** | **Shipping & Interface** | Interactive Streamlit UI (`app.py`), Twilio WhatsApp Bot (`whatsapp_bot.py`), HF Spaces Config | [Week 4 Guide](docs/week4_shipping_ui.md) |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    subgraph UI ["Week 4: Presentation & Channels"]
        WebUI["Streamlit Chat Interface (app.py)"]
        WhatsApp["WhatsApp Twilio Webhook (whatsapp_bot.py)"]
    end

    subgraph Defense ["Week 3: Safety & Tool Calling"]
        Guard["Guardrails (PII Masking & Policy)"]
        RedTeam["Red-Team Defense (Prompt Injection Block)"]
        Tools["Agent Tools (ReAct: Time, Math, Schedule)"]
    end

    subgraph Memory ["Week 2: Memory & RAG"]
        RAG["RAG Engine (TF-IDF & Cosine Similarity)"]
        Context["Context Manager (Sliding Window & Token Budget)"]
        PersonalData[("data/me/ (Bio, Projects, FAQs)")]
    end

    subgraph Core ["Week 1: LLM Engine"]
        Persona["Persona Prompt Builder"]
        Client["Universal LLM Client (Groq Llama 3.3 / Mock)"]
    end

    User([User Prompt]) --> WebUI & WhatsApp
    WebUI & WhatsApp --> RedTeam
    RedTeam --> Guard
    Guard --> Tools
    Tools <--> RAG
    PersonalData --> RAG
    RAG --> Context
    Tools <--> Client
    Persona --> Client
    Context --> Client
    Client --> Guard
    Guard --> WebUI & WhatsApp
```

---

## ⚡ Quickstart

### 1. Clone the repository
```bash
git clone https://github.com/jezreal-dev/digital-twin-atf.git
cd digital-twin-atf
```

### 2. Configure Environment Variables
Copy the example environment configuration:
```bash
cp .env.example .env
```
Edit `.env` to include your free Groq API key from [console.groq.com](https://console.groq.com):
```env
GROQ_API_KEY=gsk_your_groq_key_here
USER_NAME=Jezreal Momoh
```
*(Note: If you run without an API key, the system automatically runs in deterministic local offline mode for instant zero-dependency testing!)*

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Launch the Interactive Streamlit Web App
```bash
streamlit run app.py
```
Open your browser to `http://localhost:8501`.

---

## 📂 Project Organization

```
digital-twin-atf/
├── app.py                      # Week 4: Streamlit Interactive Web Application
├── whatsapp_bot.py             # Week 4: Twilio WhatsApp Webhook Endpoint
├── requirements.txt            # Python dependencies
├── .env.example                # Configuration template
│
├── data/
│   └── me/                     # Personal knowledge base (Your Twin's Long-Term Memory)
│       ├── bio.md              # Personal background, education, and ATF journey
│       ├── projects.md         # Key repositories and projects
│       └── faq.md              # Standard answers to frequent inquiries
│
├── docs/                       # Complete course documentation and study notes
│   ├── GLOSSARY.md             # Unified 4-week glossary with real-world analogies
│   ├── week1_foundations.md    # Week 1: Probability, Transformers & APIs
│   ├── week2_memory_rag.md     # Week 2: Chunking, Context Windows & RAG
│   ├── week3_safety_agents.md  # Week 3: Tools, ReAct Agents & Guardrails
│   └── week4_shipping_ui.md    # Week 4: Streamlit, Deployment & WhatsApp
│
├── briefs/                     # Architectural specs and blueprints
│   ├── curriculum_map.md       # Full topic-to-file mapping
│   └── digital_twin_spec.md    # Persona guidelines and boundary definitions
│
├── src/                        # Core Python Package
│   ├── core/                   # Week 1: LLM Client & Persona
│   │   ├── client.py           # Universal API client with Groq & fallback
│   │   └── persona.py          # System prompt builder
│   ├── memory/                 # Week 2: Memory & Retrieval
│   │   ├── text_processor.py   # String surgery and text chunking
│   │   ├── context_manager.py  # Token budgeting and sliding history
│   │   └── rag_engine.py       # Semantic vector index over data/me/
│   ├── safety/                 # Week 3: Safety & Tools
│   │   ├── guardrails.py       # PII scrubbing and content filtering
│   │   ├── red_team.py         # Prompt injection detection
│   │   └── agent_tools.py      # Tool registry and ReAct loop
│   └── twin.py                 # Master orchestrator uniting all 4 weeks
│
├── experiments/
│   ├── notebooks/              # All 17 original Colab course notebooks preserved
│   └── go/                     # Algorithmic string surgery experiments in Golang
│
└── tests/
    └── test_twin.py            # Automated test suite covering all modules
```

---

## 🧪 Running Automated Tests

Run the built-in test suite to verify all 4 layers:
```bash
python3 -c "
from tests.test_twin import *
for t in [test_core_client, test_persona_builder, test_text_processor_clean, 
         test_text_processor_chunk, test_context_manager_sliding_window, 
         test_rag_engine_retrieval, test_guardrails_pii_redaction, 
         test_red_team_injection_detection, test_agent_tools_and_react, 
         test_full_digital_twin_pipeline]:
    t()
print('All 10 tests passed successfully!')
"
```

---

## 📱 Mobile Reality: WhatsApp Bot

To run your digital twin on WhatsApp via Twilio:
1. Start the webhook server:
   ```bash
   uvicorn whatsapp_bot:app --host 0.0.0.0 --port 8000
   ```
2. Expose the port using ngrok:
   ```bash
   ngrok http 8000
   ```
3. Set your Twilio WhatsApp Sandbox webhook URL to:
   `https://<your-ngrok-domain>/whatsapp`

---

## 🤝 Acknowledgments
Built with ❤️ through the **African Technology Forum (ATF)** under the *Building LLM-based AI Applications* curriculum. Special thanks to the ATF team for fostering the next generation of African digital leadership and AI innovators.
