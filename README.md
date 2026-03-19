# 📄 LLM-Based Document Search (AI Knowledge Assistant)

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-red)
![Docker](https://img.shields.io/badge/Docker-Container-blue)
![AWS](https://img.shields.io/badge/AWS-Cloud-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

---

## 🚀 Overview

An **AI-powered document search assistant** that allows users to:

* 📂 Upload documents (PDF, TXT, DOCX)
* 🔍 Ask natural language questions
* 🧠 Get context-aware answers using LLMs

This project implements a **Retrieval-Augmented Generation (RAG)** pipeline using:

* **FAISS** for vector search
* **Sentence Transformers** for embeddings
* **OpenAI GPT models** for answer generation

---

## 🧠 Key Features

### ✅ Core Features

* Upload and process documents (PDF, TXT, DOCX)
* Semantic search using vector embeddings
* Context-aware answers via LLM (RAG)
* FastAPI backend with REST APIs
* Streamlit interactive frontend

### 🚀 Advanced Features

* PDF text extraction and chunking
* FAISS vector database for similarity search
* Secure API key management using `.env`
* Modular architecture (routes, utils, pipeline)
* Unit testing with `pytest`
* Error handling and validation

---

## 🏗️ Architecture

```text
User (Streamlit UI)
        ↓
FastAPI Backend (routes.py)
        ↓
RAG Pipeline (rag_pipeline.py)
        ↓
Embeddings (SentenceTransformers)
        ↓
FAISS Vector DB
        ↓
OpenAI LLM (GPT)
        ↓
Final Answer
```

---

## 📁 Project Structure

```bash
llm-doc-search/
│
├── app/
│   ├── main.py
│   ├── routes.py
│   ├── rag_pipeline.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── utils.py
│
├── frontend/
│   └── streamlit_app.py
│
├── tests/
│   └── test_api.py
│
├── requirements.txt
├── .env
└── README.md
```

---

## ⚙️ Tech Stack

| Layer      | Technology           |
| ---------- | -------------------- |
| Backend    | FastAPI              |
| Frontend   | Streamlit            |
| Embeddings | SentenceTransformers |
| Vector DB  | FAISS                |
| LLM        | OpenAI GPT           |
| Testing    | Pytest               |
| DevOps     | Docker, AWS          |

---

## 🔐 Environment Setup

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

⚠️ Never commit this file to GitHub.

---

## 🐍 Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/llm-doc-search.git
cd llm-doc-search
```

---

### 2️⃣ Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

### 🔹 Start Backend

```bash
python -m uvicorn app.main:app --reload
```

👉 Open: http://127.0.0.1:8000/docs

---

### 🔹 Start Frontend

```bash
streamlit run frontend/streamlit_app.py
```

👉 Open: http://localhost:8501

---

## 📂 How to Use

### 1️⃣ Upload Document

* Go to UI
* Upload PDF/TXT/DOCX
* System extracts and indexes content

### 2️⃣ Ask Questions

Example:

```
What is this document about?
```

### 3️⃣ Get AI Answer

* Context-aware response generated using RAG pipeline

---

## 🧪 Running Tests

```bash
PYTHONPATH=. pytest -v
```

✅ Covers:

* API endpoints
* Error handling
* Mocked LLM responses

---

## 🐳 Docker (Optional)

```bash
docker-compose up --build
```

---

## ☁️ Deployment (AWS EC2)

* Launch EC2 instance
* Install Docker
* Clone repo
* Run container

---

## ⚠️ Limitations

* FAISS index is in-memory (data resets on restart)
* No authentication (yet)
* Limited document formats

---

## 🚀 Future Improvements

* 💾 Persistent FAISS index
* 💬 Chat history (multi-turn conversation)
* 📊 Retrieval evaluation (RAGAS)
* 🌐 Deploy on AWS with public URL
* 🔐 Authentication system
* 🌍 Multi-language support

## 🧑‍💻 Author

**Subhankar Biswas**

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
