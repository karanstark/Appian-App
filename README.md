# 🤖 Just-in-Time Knowledge Retrieval Agent (Appian-App)

**Agent // Nexus** is a Just-in-Time Knowledge Retrieval Agent designed to assist support teams by proactively retrieving relevant policy clauses and generating compliance-focused guidance.

It features a **Cyberpunk-themed UI**, a **RAG (Retrieval-Augmented Generation)** engine, and an **Integrated Local LLM** (Flan-T5).

---

## ✨ Features

- **🔎 Intelligent Retrieval**: Uses RAG to find precise policy sections from a document knowledge base.
- **🧠 Local AI Reasoning**: Powered by `google/flan-t5-small` to generate summaries and actionable advice without external API costs.
- **🎨 Cyberpunk UI**: A fully custom-styled Streamlit interface with neon aesthetics, animations, and high-contrast visuals.
- **⚡ Proactive Citations**: Every response includes direct links to source documents and page numbers.

## 🛠️ Installation

### Prerequisites
- Python 3.10+
- Pip

### Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/karanstark/Appian-App.git
   cd Appian-App
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   *Note: This will install `torch`, `transformers`, and `streamlit`.*

## 🚀 Usage

### Run the Web UI (Recommended)
Launch the interactive dashboard:
```bash
streamlit run src/app.py
```
Access the app at `http://localhost:8501`.

### Run via CLI
For headless testing:
```bash
python src/main.py --claim_type "Flood Insurance" --state "Florida" --priority "High"
```

## 📂 Project Structure

- `knowledge_base/`: Stores your policy PDFs and Text files.
- `src/`:
  - `app.py`: Streamlit User Interface.
  - `llm_engine.py`: Handles loading and generation with the Local LLM.
  - `rag_engine.py`: Vector search and document processing logic.
  - `main.py`: Command-line entry point.

## 🛡️ License
MIT
