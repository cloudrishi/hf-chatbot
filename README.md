# 🦙 Local AI Chatbot — Llama 3.2

A multi-turn conversational AI chatbot built with Python, Gradio, and Llama 3.2 running locally via Ollama. No API keys, no cloud dependencies — fully private and runs on your machine.

## 🚀 Tech Stack

| Layer   | Technology     |
| ------- | -------------- |
| UI      | Gradio         |
| Backend | Python         |
| LLM     | Llama 3.2 (3B) |
| Runtime | Ollama         |

## 📋 Prerequisites

- Python 3.11+
- [Ollama](https://ollama.com) installed and running
- Llama 3.2 model pulled locally

## ⚙️ Setup

### 1. Pull the model

```bash
ollama pull llama3.2
```

### 2. Start Ollama

```bash
ollama serve
```

### 3. Clone the repo

```bash
git clone https://github.com/cloudrishi/hf-chatbot.git
cd hf-chatbot
```

### 4. Create virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the app

```bash
python app.py
```

Open your browser at `http://127.0.0.1:7860`

## 💬 Features

- Multi-turn conversation with full context history
- Runs 100% locally — no data sent to the cloud
- Clean Gradio chat UI
- Ollama REST API integration

## 🔮 Future Enhancements

- [ ] Streaming responses
- [ ] System prompt / persona customization
- [ ] Swap model via UI dropdown (llama3.2, codellama)
- [ ] Docker containerization

## 🏗️ Architecture
