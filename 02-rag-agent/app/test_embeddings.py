from embeddings import create_embeddings


embeddings = create_embeddings()


vector = embeddings.embed_query(
    "remote work policy"
)


print("Vector size:", len(vector))

print("First 5 values:")
print(vector[:5])
