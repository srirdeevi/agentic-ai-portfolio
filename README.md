# Agentic AI Portfolio Architecture
# Basic Tool Use
               User
                |
                v
        Agent Controller
            |
        ----------------
        |              |
        Calculator     Weather
                 |
                Result

# Worflow Usecase
        User message
            |
            v
        GPT model
            |
            v
        "I need weather tool"
            |
            v
        Call Python function
            |
            v
        Return answer

# RAG Agent

              User Input
                  |
                  v
            Agent Controller
                  |
        ----------------------
        |                    |
    Decide Action        Unknown
                |
                v
            Call Tool
                |
                v
            Response

# Workflow Usecase

02-rag-agent
------------
            Documents
                |
                v
            Text Splitter
                |
                v
            Embeddings
                |
                v
            Vector Store
                |
                v
            Retriever
                |
                v
            LLM
                |
                v
            Answer

# Technologies Used
python, chromadb, langchain, openai, llamaindex, pydantic, fastapi, uvicorn, pytest, pytest-asyncio, pytest-mock
