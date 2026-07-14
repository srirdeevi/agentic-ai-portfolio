from fastapi import FastAPI

from app.document_loader import load_documents
from app.text_splitter import split_documents
from app.embeddings import create_embeddings
from app.vector_store import create_vector_store
from app.retriever import create_retriever
from app.rag import create_rag_prompt
from app.llm import create_llm


app = FastAPI(
    title="RAG Agent API"
)


# Initialize RAG pipeline once

documents = load_documents()

chunks = split_documents(documents)

embeddings = create_embeddings()

vector_store = create_vector_store(
    chunks,
    embeddings
)

retriever = create_retriever(
    vector_store
)

llm = create_llm()



@app.get("/search")
def search(question: str):

    results = retriever.invoke(question)

    prompt = create_rag_prompt(
        question,
        results
    )

    answer = llm.invoke(prompt)

    return {
        "question": question,
        "answer": answer
    }
