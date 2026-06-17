# RAG QA System

A Retrieval-Augmented Generation (RAG) application that answers questions about the AWS Customer Agreement using semantic search and a local Large Language Model (LLM).

The system combines document retrieval, language model generation, analytics logging, and a simple web interface to provide grounded answers from a legal document.

---

# Project Overview

Large legal and contractual documents are difficult to search manually. Traditional keyword search often fails when users ask questions using wording different from the original document.

This project addresses that challenge using Retrieval-Augmented Generation (RAG).

Instead of sending the entire AWS Customer Agreement to a language model, the system:

1. Extracts and processes the document.
2. Splits it into searchable chunks.
3. Converts chunks into vector embeddings.
4. Retrieves the most relevant sections for a query.
5. Generates an answer grounded in the retrieved context.
6. Logs query analytics for monitoring and evaluation.

The goal is to provide accurate answers while reducing hallucinations and keeping the solution lightweight and locally deployable.

---

# Features

* Question answering over the AWS Customer Agreement
* Semantic retrieval using vector embeddings
* Local LLM inference through Ollama
* FastAPI backend API
* Streamlit frontend
* SQLite query logging
* Analytics dashboard
* Source-aware responses
* Out-of-scope query detection

---

# System Architecture

The application follows a Retrieval-Augmented Generation architecture.

## Workflow

1. Load the AWS Customer Agreement PDF.
2. Extract text from the document.
3. Split text into overlapping chunks.
4. Generate embeddings using Sentence Transformers.
5. Store embeddings in a FAISS vector index.
6. Receive user questions through the Streamlit frontend.
7. Retrieve the most relevant chunks using semantic similarity search.
8. Send retrieved context to a local LLM via Ollama.
9. Generate a grounded answer.
10. Store analytics in SQLite.
11. Display analytics in Streamlit.

## Architecture Diagram

```
User
  │
  ▼
Streamlit Frontend
  │
  ▼
FastAPI Backend
  │
  ▼
Sentence Transformer
  │
  ▼
FAISS Vector Search
  │
  ▼
Relevant Context
  │
  ▼
Ollama LLM
  │
  ▼
Generated Answer
  │
  ▼
SQLite Logging
  │
  ▼
Analytics Dashboard
```

---

# Technology Stack

## Backend

* FastAPI
* Python 3.11

## AI Components

* Sentence Transformers
* all-MiniLM-L6-v2
* FAISS
* Ollama
* Gemma / Phi local LLM

## Database

* SQLite

## Frontend

* Streamlit

---

# Design Decisions

## Why Retrieval-Augmented Generation?

Sending the entire AWS agreement directly to an LLM is inefficient and may exceed context limits.

Using RAG allows the system to retrieve only the most relevant portions of the document before generation.

Benefits:

* Better scalability
* Lower computational cost
* Reduced hallucinations
* Improved answer grounding

---

## Why Sentence Transformers?

The all-MiniLM-L6-v2 model provides a strong balance between semantic retrieval quality and computational efficiency.

It performs well while remaining lightweight enough to run locally.

---

## Why FAISS?

FAISS provides efficient vector similarity search without requiring additional infrastructure.

For a single-document knowledge base, FAISS offers excellent performance with minimal complexity.

---

## Why Ollama?

Ollama allows local execution of language models.

Advantages:

* No API costs
* Offline operation
* Easy experimentation with different models
* Fully self-contained solution

---

## Why FastAPI?

FastAPI provides:

* Automatic API documentation
* High performance
* Request validation
* Simple integration with AI pipelines

---

## Why SQLite?

The assignment requires logging and analytics but does not require a production database.

SQLite provides:

* Zero configuration
* Persistent storage
* Simple deployment

---

## Why Streamlit?

The assignment requires a frontend that interacts with the backend and displays analytics.

Streamlit enables rapid development of a clean interface without requiring a separate JavaScript framework.

---

# Assumptions

The following assumptions were made during development:

* The AWS Customer Agreement is the only knowledge source available.
* Questions outside the document should not be answered using external knowledge.
* The system is intended for demonstration and evaluation purposes.
* Local models are sufficient for validating the architecture.
* Analytics are intended for monitoring usage rather than enterprise observability.

---

# Limitations

* Retrieval quality depends on chunking and embedding quality.
* Small local language models may produce shorter or less detailed responses.
* The system currently supports a single document.
* No authentication or user management is implemented.
* Source attribution is limited to retrieved chunks.

---

# API Endpoints

## Health Check

```http
GET /health
```

Returns backend status.

---

## Ask Question

```http
POST /ask
```

Example Request:

```json
{
  "query": "When can AWS suspend an account?"
}
```

Example Response:

```json
{
  "answer": "AWS may suspend an account for payment breaches or other violations defined in the agreement.",
  "source": "Relevant retrieved chunk",
  "latency": 2.1
}
```

---

## Analytics

```http
GET /analytics
```

Returns:

* Total queries
* Success rate
* Failed queries
* Average latency

---

# Project Structure

```text
vestaff-rag/
│
├── backend/
│   ├── main.py
│   ├── rag.py
│   ├── database.py
│   └── utils.py
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── aws_customer_agreement.pdf
│
├── screenshots/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <repository-url>
cd vestaff-rag
```

---

## 2. Create Virtual Environment

Windows:

```bash
py -3.11 -m venv venv
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Start Ollama

Ensure Ollama is installed and a model is available.

Check installed models:

```bash
ollama list
```

Example supported models:

```text
phi
gemma:2b-instruct
```

---

## 5. Start FastAPI Backend

Open Terminal 1:

```bash
cd backend
uvicorn main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 6. Start Streamlit Frontend

Open Terminal 2:

```bash
streamlit run dashboard/app.py
```

Frontend URL:

```text
http://localhost:8501
```

---

# Testing

The system was tested using more than 30 queries, including:

### In-Scope Questions

* When can AWS suspend an account?
* Can AWS increase prices?
* What happens after termination?
* Who owns customer data on AWS?

### Out-of-Scope Questions

* Who is Tony Stark?

Out-of-scope questions are expected to return a fallback response indicating that the information is not available in the document.

---



# Author

Annamma Thomas

LinkedIn:
[www.linkedin.com/in/annammathomas357](http://www.linkedin.com/in/annammathomas357)
