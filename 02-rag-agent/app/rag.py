def create_rag_prompt(question, documents):

    context = "\n\n".join(
        [
            doc.page_content
            for doc in documents
        ]
    )

    prompt = f"""
Answer the question using only the context below.

Context:
{context}

Question:
{question}
"""

    return prompt
