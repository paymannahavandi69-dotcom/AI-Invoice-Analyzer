# 🧾 AI Invoice Analysis & Management System

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![CrewAI](https://img.shields.io/badge/CrewAI-MultiAgent-orange?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Celery](https://img.shields.io/badge/Celery-37814A?style=for-the-badge&logo=celery&logoColor=white)

A **production-ready, full-stack AI application** designed to automatically extract, analyze, and manage data from invoice images. This system leverages Multi-Agent AI, Retrieval-Augmented Generation (RAG), and Background Task Processing to deliver fast, secure, and accurate results.

---

## ✨ Key Features

- **Multi-Agent AI (CrewAI):** Specialized agents (Analyst, Researcher, Writer) collaborate sequentially to analyze images and generate detailed reports.
- **Multimodal AI & OCR:** Extracts text and pricing data directly from invoice images using advanced Vision models.
- **Hybrid RAG Search:** Combines BM25 (keyword search) and Vector (semantic search) with Flashrank reranking for highly accurate data retrieval.
- **Background Processing (Celery):** Handles heavy AI tasks asynchronously to prevent API timeouts and ensure a smooth user experience.
- **Security Guardrails:** Built-in prompt injection protection to ensure safe AI interactions and block malicious inputs.
- **Automated Voice Response:** Converts AI text responses into natural-sounding audio using Edge-TTS (Whisper integration ready).
- **Interactive UI (Streamlit):** A beautiful, user-friendly dashboard for uploading invoices and approving extracted prices.

---

## 🛠️ Tech Stack

**Core & Backend:**
- **FastAPI & Pydantic:** High-performance API routing and data validation.
- **Celery:** Distributed task queue for background AI processing.
- **SQLite & SQLAlchemy:** Lightweight, reliable database for managing pending prices.
- **Python 3.12:** Utilizing modern OOP, Async/Await, and strict type hinting.

**Artificial Intelligence & LLMs:**
- **CrewAI:** Orchestrating multi-agent teams with tools and memory.
- **LangChain:** Managing LLM chains, prompts, and output parsers.
- **Groq API:** Ultra-fast inference using Llama 3 / GPT-OSS models.
- **RAG (Retrieval-Augmented Generation):** Hybrid Search (BM25 + ChromaDB Vector Store).
- **Ollama & HuggingFace:** Local embeddings for memory and vectorization.
- **LLM Guard:** Security and Prompt Injection defense.

**Frontend & Tools:**
- **Streamlit:** Interactive, responsive web interface.
- **Edge-TTS:** Free, high-quality Text-to-Speech conversion.
- **Git & GitHub:** Version control and collaboration.

---

## 🏗️ System Architecture

The system is built on a modern, decoupled microservices-inspired architecture:
1. **Frontend (Streamlit):** Handles user uploads and displays results.
2. **Backend (FastAPI):** Receives requests, validates security, and assigns tasks to the queue.
3. **Worker (Celery):** Picks up tasks from the queue and executes the CrewAI multi-agent workflow.
4. **Database (SQLite):** Stores extracted prices for admin approval.

---

## 🚀 Local Setup & Installation

### 1. Prerequisites
Ensure you have Python 3.12+ installed. Clone the repository and set up a virtual environment:
```bash
git clone https://github.com/paymannahavandi69-dotcom/AI-Invoice-Analyzer.git
cd AI-Invoice-Analyzer
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
