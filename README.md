# 📧 AI Email Response Agent

An AI-powered email assistant that generates intelligent replies to incoming emails using natural language understanding. Built using Python and modern GenAI frameworks like LangChain and LangGraph, with observability powered by Langfuse and an interactive UI powered by Streamlit.

---

## 🚀 Overview

The AI Email Response Agent allows users to input an email, and the system automatically generates a context-aware, professional response using AI.

Instead of manually drafting replies, users can simply paste an email and let the AI generate a suitable response — saving time and improving productivity.

This project demonstrates real-world usage of LLMs combined with agent workflows, structured reasoning, observability, and a user-friendly interface.

---

## ✨ Features

- 🤖 AI-generated email replies using Google Gemini  
- 🧠 Natural language understanding of incoming emails  
- 🔗 Workflow orchestration using LangGraph  
- 🔄 Prompt chaining and logic handling via LangChain  
- 📊 Observability and tracing using Langfuse  
- 🌐 Interactive UI using Streamlit  
- ⚡ CLI + Web-based interaction  
- 🛠️ Lightweight dependency management using `uv`  

---

## 🧰 Tech Stack

- **Language:** Python  
- **LLM:** Google Gemini API  
- **Frameworks:** LangChain, LangGraph  
- **Observability:** Langfuse  
- **Frontend/UI:** Streamlit  
- **Package Manager:** uv  

---

## ⚙️ Prerequisites

Before running this project, ensure you have:

- Python 3.10 or higher  
- uv package manager installed  
- Google Gemini API Key  
- (Optional) Langfuse API keys for tracing  

---

## 🛠️ Installation

1. Clone the repository:

```bash
git clone https://github.com/viishalvermaa/email-agent.git
```

2. Navigate to the project directory:

```bash
cd email-agent
```

3. Install dependencies:

```bash
uv sync
```

4. Configure environment variables:
- Add your Gemini API key
- (Optional) Add Langfuse keys for observability

---

## ▶️ Usage

### 🖥️ CLI Mode

Run the application:

```bash
uv run main.py
```

Run the web interface:

```bash
uv run streamlit run main.py
```
