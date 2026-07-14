from agents.researcher import ResearchAgent
from agents.writer import WriterAgent


class Orchestrator:

    def __init__(self):

        self.researcher = ResearchAgent()
        self.writer = WriterAgent()


    def execute(self, topic):

        print("Starting research...")

        research = self.researcher.research(topic)


        print("Research completed.")
        print("Starting writing...")


        article = self.writer.write(research)


        print("Writing completed.")


        return article
