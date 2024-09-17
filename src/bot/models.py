from langchain_huggingface import HuggingFaceEndpoint, HuggingFaceEmbeddings
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

# Load variables from .env file
load_dotenv()
HUGGINGFACE_HUB_TOKEN = os.getenv('HUGGINGFACE_HUB_TOKEN')
repo_id = os.getenv('LLM_REPO')

# Initialize large language model and embedding model
llm = HuggingFaceEndpoint( repo_id=repo_id, huggingfacehub_api_token=HUGGINGFACE_HUB_TOKEN)
embedding_function = HuggingFaceEmbeddings(model_name= "all-MiniLM-L6-v2") 

# Initialize vector store and retriever
vectorstore = Chroma(embedding_function=embedding_function,persist_directory = "./chroma_db")
retriever = vectorstore.as_retriever()

system_prompt = (
    "You are an assistant for question-answering tasks. "
    "Use the following pieces of retrieved context to answer "
    "the question. If you don't know the answer, say that you "
    "don't know. Use three sentences maximum and keep the "
    "answer concise."
    "\n\n"
    "{context}"
)
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        ("human", "{input}"),
    ]
)

qa_chain = create_stuff_documents_chain(llm, prompt)
chain = create_retrieval_chain(retriever, qa_chain)


def process_message(query):
    response = chain.invoke({"input": query})
    return response['answer']
