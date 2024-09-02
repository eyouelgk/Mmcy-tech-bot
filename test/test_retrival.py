# src/tests/test_retrieval.py
from src.bot.retrieval import retrieve_document

def test_retrieve_document():
    response = retrieve_document("Tell me about the HR policy.")
    assert "HR" in response
