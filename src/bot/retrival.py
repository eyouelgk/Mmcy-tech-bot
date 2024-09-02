# src/bot/retrieval.py
import faiss
import numpy as np
from transformers import pipeline

# Mock document database
documents = [
    {"title": "HR Policy", "content": "The HR policy covers attendance, leave management, and conduct."},
    {"title": "Leave Policy", "content": "Employees are entitled to 20 days of paid leave per year."},
]

# Load FAISS index
index = faiss.IndexFlatL2(768)
document_embeddings = np.array([np.random.rand(768) for _ in documents])
index.add(document_embeddings)

# Load transformer model for RAG
rag = pipeline("question-answering")

def retrieve_document(query: str) -> str:
    # Simulate embedding for the query
    query_embedding = np.random.rand(768).reshape(1, -1)
    D, I = index.search(query_embedding, k=1)
    
    if D[0][0] < 0.5:  # Example threshold
        document = documents[I[0][0]]
        response = rag(question=query, context=document["content"])
        return response["answer"]
    return None
