from langchain_huggingface import HuggingFaceEndpoint, HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

# from langchain.chains.question_answering import load_qa_chain
# from langchain.chains import RetrievalQA 

# Load variables from .env file
load_dotenv()
HUGGINGFACE_HUB_TOKEN = os.getenv('HUGGINGFACE_HUB_TOKEN')
repo_id = os.getenv('LLM_REPO')
pdf = os.getenv('PDF')



# load resource 
loader = PyPDFLoader(pdf)
data  = loader.load()

# Initialize large language model and embedding model
llm = HuggingFaceEndpoint( repo_id=repo_id, huggingfacehub_api_token=HUGGINGFACE_HUB_TOKEN)
embedding_function = HuggingFaceEmbeddings(model_name= "all-MiniLM-L6-v2") 


# Chunk loaded data 
text_splitter = RecursiveCharacterTextSplitter(separators="\n\n", chunk_size=1000, chunk_overlap=200)
texts = text_splitter.split_documents(data)

# Initialize vector store and retriever
vectorstore = Chroma.from_documents(texts,embedding_function,persist_directory = "./chroma_db")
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
