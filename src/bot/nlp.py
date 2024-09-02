import spacy
from src.bot.retrieval import retrieve_document

#spaCy model
nlp = spacy.load("en_core_web_sm")

def process_message(message: str) -> str:
    doc = nlp(message)
    
    # Simple entity recognition and intent detection
    if "leave" in message.lower():
        return "You can manage your leaves using the HR portal."
    
    # Fallback to document retrieval
    response = retrieve_document(message)
    return response or "I'm not sure how to help with that."
