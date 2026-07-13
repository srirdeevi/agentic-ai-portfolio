from document_loader import load_documents
from text_splitter import split_documents
from embeddings import create_embeddings
from vector_store import create_vector_store
from retriever import create_retriever


documents = load_documents()

chunks = split_documents(documents)

embeddings = create_embeddings()

vector_store = create_vector_store(
    chunks,
    embeddings
)


retriever = create_retriever(vector_store)


question = "How many days can employees work remotely?"


results = retriever.invoke(question)


for result in results:
    print("----------------")
    print(result.page_content)
