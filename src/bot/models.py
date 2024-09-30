from langchain_huggingface import HuggingFaceEmbeddings #,HuggingFaceEndpoint
from langchain_cohere import ChatCohere
from langchain_chroma import Chroma
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from create_database import generate_data_store
from dotenv import load_dotenv
import os

# Load variables from .env file
generate_data_store()
load_dotenv()
CHROMA_PATH = "./chroma_db"
COHERE_API_KEY = os.getenv("COHERE_API_KEY")
# HUGGINGFACE_HUB_TOKEN = os.getenv('HUGGINGFACE_HUB_TOKEN')
# repo_id = os.getenv('LLM_REPO') # huggingface repo id

# Initialize large language model and embedding model

model = ChatCohere(model="command-r-plus", cohere_api_key=COHERE_API_KEY)
embedding_function = HuggingFaceEmbeddings(model_name= "all-MiniLM-L6-v2") 
# llm = HuggingFaceEndpoint(repo_id=repo_id, huggingfacehub_api_token=HUGGINGFACE_HUB_TOKEN)

# Initialize vector store 
vectorstore = Chroma(embedding_function=embedding_function,persist_directory = CHROMA_PATH)
retriever = vectorstore.as_retriever()

system_prompt = (
    "You are an assistant designed to assist users by providing information based on the context provided."
    "If you don't know the answer, politetly inform that you do not have the information and refer them to People Operations"
    "You must not guess, provide information that is not explicitly mentioned, hallucinate or create answers ."
    "Give only the answer, and keep it concise."
    "\n\n"
    "{context}"
)
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        ("human", "{input}"),
    ]
)

chain = (
    {'context': retriever, 'input': RunnablePassthrough()}
    | prompt
    | model
    | StrOutputParser()
)

def process_message(query):
    response = chain.invoke(query)
    return response
