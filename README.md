# 🧾 AI Invoice Analysis & Management System

A production-ready, full-stack AI application designed to automatically extract, analyze, and manage data from invoice images. This system leverages Multi-Agent AI (CrewAI), Retrieval-Augmented Generation (RAG), and Background Task Processing to deliver fast, secure, and accurate results.

## ✨ Key Features

- **Multi-Agent AI (CrewAI):** Specialized agents (Analyst, Researcher, Writer) collaborate to analyze images and generate reports.
- **Advanced OCR:** Extracts text and pricing data directly from invoice images.
- **Hybrid RAG Search:** Combines BM25 (keyword search) and Vector (semantic search) for highly accurate data retrieval.
- **Background Processing (Celery & SQLite):** Handles heavy AI tasks asynchronously to prevent API timeouts.
- **Security Guardrails:** Built-in prompt injection protection to ensure safe AI interactions.
- **Automated Voice Response:** Converts AI text responses into natural-sounding audio.
- **Interactive UI (Streamlit):** A beautiful, user-friendly dashboard for uploading invoices and approving extracted prices.

## 🛠️ Tech Stack

- **Backend:** FastAPI, Python 3.10+
- **AI Framework:** CrewAI, LangChain, Groq API
- **Database:** SQLite (Local), ChromaDB (Vector Store)
- **Task Queue:** Celery
- **Frontend:** Streamlit
- **Search:** Flashrank (Reranking), BM25, HuggingFace Embeddings / Ollama

## 🚀 Local Setup & Installation

### 1. Prerequisites
Ensure you have Python 3.10 or higher installed. 

### 2. Install Dependencies
Clone the repository and install the required packages:
```bash
pip install -r requirements.txt
