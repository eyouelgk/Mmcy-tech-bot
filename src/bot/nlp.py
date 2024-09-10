from langchain_community.vectorstores import Chroma
# from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEndpoint, HuggingFaceEmbeddings
from langchain.chains.question_answering import load_qa_chain
from dotenv import load_dotenv
import os

load_dotenv()
HUGGINGFACE_HUB_TOKEN = os.getenv('HUGGINGFACE_HUB_TOKEN')
repo_id = os.getenv('LLM_REPO')
pdf = os.getenv('PDF')

loader = PyPDFLoader(pdf)
data  = loader.load()
embedding_function = HuggingFaceEmbeddings() #SentenceTransformerEmbeddings(model_name= "all-MiniLM-L6-v2")

text_splitter = RecursiveCharacterTextSplitter(separators="\n\n", chunk_size=2000, chunk_overlap=0)
texts = text_splitter.split_documents(data)

vectorstore = Chroma.from_documents(texts,embedding_function)
llm = HuggingFaceEndpoint( repo_id=repo_id, huggingfacehub_api_token=HUGGINGFACE_HUB_TOKEN)
chain = load_qa_chain(llm, chain_type="stuff")

def process_message(query: str) -> str:
    docs = vectorstore.similarity_search(query)
    response = chain.run(input_documents=docs, question=query)
    return response
