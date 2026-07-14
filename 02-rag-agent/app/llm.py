from langchain_ollama import OllamaLLM


def create_llm():

    llm = OllamaLLM(
        model="tinyllama",
        temperature=0
    )

    return llm
