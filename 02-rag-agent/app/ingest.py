from document_loader import load_documents
from text_splitter import split_documents
from embeddings import create_embeddings
from vector_store import create_vector_store


print("Starting ingestion...")


documents = load_documents()

chunks = split_documents(documents)

embeddings = create_embeddings()

create_vector_store(
    chunks,
    embeddings
)


print("Ingestion complete!")
