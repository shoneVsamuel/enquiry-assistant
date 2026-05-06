from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

CATALOG_PATH = os.path.join(os.path.dirname(__file__), "../data/course_catalog.pdf")

def load_rag_chain():
    loader = PyPDFLoader(CATALOG_PATH)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vectorstore = FAISS.from_documents(chunks, embeddings)

    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.3)

    return retriever, llm

retriever, llm = load_rag_chain()

def query_rag(question: str) -> str:
    docs = retriever.invoke(question)
    context = "\n".join([doc.page_content for doc in docs])
    prompt = f"""You are a helpful course enquiry assistant.
Use the following course information to answer the question.

Course Info:
{context}

Question: {question}

Answer clearly and concisely."""
    response = llm.invoke(prompt)
    return response.content