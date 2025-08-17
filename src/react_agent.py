from langchain.agents import Tool, initialize_agent
from src.tools import memory_retrieval_tool_prev
from langchain.schema import HumanMessage
from src.gemini import llm

# Agent Query Function using LangChain's Agent Executor
def agent_query(user_query: str, user_id: str) -> str:
    # Define the tools for the agent
    tools = [
        Tool(
            name="MemoryRetrieval",
            func=lambda q: memory_retrieval_tool_prev(q, user_id),
            description="Retrieves and summarizes past diagnoses from stored medical records."
        ),
        #Tool(
            #name="ExternalMedicalSearch",
            #func=external_medical_search,
            #description="Searches external medical databases for the latest medical guidelines and treatment updates."
        #),
        Tool(
            name="LLMResponse",
            func=lambda q: llm.invoke([HumanMessage(content=q)]),
            description="Generates a human-like response using the LLM."
        )
    ]
    # Initialize the agent with a ReAct strategy. The agent will decide which tool(s) to use.
    agent = initialize_agent(tools, llm, agent="zero-shot-react-description", verbose=True)
    result = agent.run(user_query)
    return result