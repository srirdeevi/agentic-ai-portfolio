from langchain_ollama import OllamaLLM


class ResearchAgent:

    def __init__(self):
        self.llm = OllamaLLM(
            model="tinyllama",
            temperature=0
        )

    def research(self, topic):

        prompt = f"""
You are a research agent.

Research the topic below.
Provide important facts and key points.

Topic:
{topic}

Return bullet points.
"""

        response = self.llm.invoke(prompt)

        return response
