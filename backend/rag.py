from sentence_transformers import SentenceTransformer
import numpy as np
import faiss
import ollama
# Load embedding model once
model = SentenceTransformer("all-MiniLM-L6-v2")

# Global storage
index = None
stored_chunks = []


def build_vector_store(chunks):
    global index, stored_chunks

    stored_chunks = chunks

    print("Generating embeddings...")
    embeddings = model.encode(chunks)

    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    return len(chunks)


def search_chunks(query, top_k=3):
    global index, stored_chunks

    query_embedding = model.encode([query])
    query_embedding = np.array(query_embedding).astype("float32")

    distances, indices = index.search(query_embedding, top_k)

    results = []
    for idx in indices[0]:
        results.append(stored_chunks[idx])

    return results




def generate_answer(query):
    relevant_chunks = search_chunks(query)

    context = "\n\n".join(relevant_chunks)

    prompt = f"""
You are a legal document question-answering assistant.

Your task is to answer questions ONLY using the provided AWS Customer Agreement context.

STRICT RULES:
1. Use only the context provided below.
2. Do NOT use outside knowledge.
3. If the answer is not explicitly or reasonably inferable from the context, reply EXACTLY:
Answer not found in document.
4. Do NOT contradict yourself.
5. Give concise, factual answers in bullet points when multiple conditions exist.
6.Prefer copying or closely paraphrasing the document's wording.
7. Do not generalize, summarize, or combine conditions.
8. Every bullet point must be directly supported by the context.
Context:
{context}

Question:
{query}

Answer:
"""

    response = ollama.chat(
        model="gemma:2b-instruct",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    answer = response["message"]["content"].strip()
    answer = answer.replace("<br>", "\n")

    return answer

