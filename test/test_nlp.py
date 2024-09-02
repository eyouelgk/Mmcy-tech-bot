# src/tests/test_nlp.py
from src.bot.nlp import process_message

def test_process_message():
    response = process_message("How many leave days do I have?")
    assert "leave" in response.lower()
