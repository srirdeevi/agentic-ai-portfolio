from document_loader import load_documents
from text_splitter import split_documents
from embeddings import create_embeddings
from vector_store import create_vector_store
from retriever import create_retriever
from rag import create_rag_prompt
from llm import create_llm


# 1. Load documents
documents = load_documents()


# 2. Split documents into chunks
chunks = split_documents(documents)


# 3. Create embeddings
embeddings = create_embeddings()


# 4. Create vector store
vector_store = create_vector_store(
    chunks,
    embeddings
)


# 5. Create retriever
retriever = create_retriever(
    vector_store
)


# 6. User question
question = "How many days can employees work remotely?"


# 7. Retrieve relevant context
results = retriever.invoke(question)


# 8. Create RAG prompt
prompt = create_rag_prompt(
    question,
    results
)


# 9. Generate answer
llm = create_llm()

answer = llm.invoke(prompt)


print("\nQuestion:")
print(question)

print("\nAnswer:")
print(answer)
