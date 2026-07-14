from document_loader import load_documents
from text_splitter import split_documents
from embeddings import create_embeddings
from vector_store import create_vector_store
from retriever import create_retriever
from rag import create_rag_prompt
from llm import create_llm
from langchain_chroma import Chroma
from embeddings import create_embeddings


# Load documents
embeddings = create_embeddings()


vector_store = Chroma(
    persist_directory="../vectorstore",
    embedding_function=embeddings
)

# Create retriever
retriever = create_retriever(
    vector_store
)

# Create LLM
llm = create_llm()


print("RAG Assistant is ready!")
print("Type 'exit' to quit.\n")


while True:

    question = input("Ask a question: ")

    if question.lower() == "exit":
        break

    results = retriever.invoke(question)

    prompt = create_rag_prompt(
        question,
        results
    )

    answer = llm.invoke(prompt)

    print("\nAnswer:")
    print(answer)
    print("\n" + "-" * 50)
