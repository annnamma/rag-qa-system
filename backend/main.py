from fastapi import FastAPI
from pydantic import BaseModel
import time
from database import init_db, log_query, get_analytics
from utils import extract_text_from_pdf, chunk_text
from rag import build_vector_store, generate_answer

app = FastAPI(title="RAG API")
init_db()

# Load PDF once at startup
pdf_path = r"R:\vestaff-rag\data\AWS Customer Agreement.pdf"
text = extract_text_from_pdf(pdf_path)
chunks = chunk_text(text)
build_vector_store(chunks)


class QueryRequest(BaseModel):
    query: str


@app.get("/")
def root():
    return {"message": "RAG API running"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask_question(request: QueryRequest):
    start = time.time()
    answer = generate_answer(request.query)
    end = time.time()
    latency = end - start

    log_query(request.query, answer, latency)

    return {
        "query": request.query,
        "answer": answer,
        "latency": round(latency, 2)
    }

@app.get("/analytics")
def analytics():
    return get_analytics()