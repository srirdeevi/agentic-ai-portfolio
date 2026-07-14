from langchain_ollama import OllamaLLM


class WriterAgent:

    def __init__(self):
        self.llm = OllamaLLM(
            model="tinyllama",
            temperature=0.3
        )

    def write(self, research):

        prompt = f"""
You are a writing agent.

Using the research notes below,
write a clear professional summary.

Research Notes:
{research}

Create a well-written response.
"""

        response = self.llm.invoke(prompt)

        return response
