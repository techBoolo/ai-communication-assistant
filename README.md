# Professional AI Communication Assistant ✨

A sleek, minimalist tool built with **LangChain**, **Ollama**, and **Streamlit** to transform rough drafts into polished, professional emails.

## 🚀 Features

- **Professional Persona**: Specialized AI prompt for rewriting rough messages into clear, grammatically perfect communication.
- **Real-time Streaming**: Watch the AI generate responses token-by-token.
- **Premium UI**: Minimalist dark-mode interface with glassmorphism effects.
- **Context-Aware**: Maintains chat history for multi-turn refinements.
- **Local-First**: Powered by Ollama (`llama3.1`) for privacy and performance.

## 🛠️ Tech Stack

- **Core**: Python 3.12+
- **Framework**: [LangChain](https://www.langchain.com/)
- **UI**: [Streamlit](https://streamlit.io/)
- **LLM**: [Ollama](https://ollama.com/) (using `llama3.1`)

## 🚦 Getting Started

### 1. Prerequisites
Ensure you have [Ollama](https://ollama.com/) installed and the model downloaded:
```bash
ollama pull llama3.1
```

### 2. Installation
This project uses `uv` for lightning-fast dependency management.
```bash
# Install dependencies
uv sync
```

### 3. Usage

#### **Streamlit Web UI (Recommended)**
Run the sleek web dashboard:
```bash
uv run streamlit run app.py
```

#### **CLI Mode**
Run the original terminal-based version:
```bash
uv run python main.py
```

## 📁 Project Structure

- `app.py`: The modern Streamlit interface.
- `main.py`: The original CLI implementation.
- `pyproject.toml`: Dependency and project configuration.

---
Built with ❤️ using LangChain + Streamlit.
