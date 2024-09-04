import faiss
import numpy as np
from transformers import pipeline
from sentence_transformers import SentenceTransformer

# Load the SentenceTransformer model for embeddings
model = SentenceTransformer('all-MiniLM-L6-v2')

# Mock document database
documents = [
    {"title": "HR Policy", "content": "The HR policy covers attendance, leave management, and conduct."},
    {"title": "Leave Policy", "content": "Employees are entitled to 20 days of paid leave per year."},
]

# Create embeddings for the documents and add them to the FAISS index
document_embeddings = np.array([model.encode(doc['content']) for doc in documents])
index = faiss.IndexFlatL2(document_embeddings.shape[1])
index.add(document_embeddings)

# Load the question-answering pipeline
rag = pipeline("question-answering", model="distilbert/distilbert-base-cased-distilled-squad")

def retrieve_document(query: str) -> str:
    # Encode the query and search in FAISS index
    query_embedding = model.encode(query).reshape(1, -1)
    D, I = index.search(query_embedding, k=1)
    
    if D[0][0] < 0.5:  # Threshold to determine if the document is relevant
        document = documents[I[0][0]]
        response = rag(question=query, context=document["content"])
        return response["answer"]
    return "I'm not sure how to help with that."
