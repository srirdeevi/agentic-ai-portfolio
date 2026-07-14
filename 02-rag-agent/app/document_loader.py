from langchain_community.document_loaders import TextLoader
from pathlib import Path


def load_documents():

    file_path = (
            Path(__file__).parent
            / "documents"
            / "company_policy.txt"
    )

    loader = TextLoader(
        str(file_path)
    )

    return loader.load()
