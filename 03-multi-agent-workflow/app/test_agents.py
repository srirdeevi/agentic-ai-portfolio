from agents.researcher import ResearchAgent
from agents.writer import WriterAgent


researcher = ResearchAgent()

research = researcher.research(
    "Artificial Intelligence in Healthcare"
)

print("=== Research Agent Output ===")
print(research)


writer = WriterAgent()

article = writer.write(research)

print("\n=== Writer Agent Output ===")
print(article)
