from langchain_community.document_loaders import TextLoader


def load_documents():

    loader = TextLoader(
        "documents/company_policy.txt"
    )

    documents = loader.load()

    return documents
