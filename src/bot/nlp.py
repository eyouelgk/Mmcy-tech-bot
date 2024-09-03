import spacy
from retrieval import retrieve_document

#spaCy model
nlp = spacy.load("en_core_web_sm")

def process_message(message: str) -> str:
    doc = nlp(message)
   
    response = retrieve_document(message)
    return response
