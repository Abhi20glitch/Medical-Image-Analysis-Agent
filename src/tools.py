from src.memory import retrieve_conversation
from langchain.schema import HumanMessage
from src.gemini import llm
from src.memory import memory


# Memory Retrieval Tool: extracts past diagnoses from stored conversation history
def memory_retrieval_tool_prev(query: str, user_id: str) -> str:
    conversation_history = retrieve_conversation(memory, user_id)
    if not conversation_history:
        return "No past medical history available."
    # Combine past conversation texts
    combined_text = "\n".join([item["content"] for item in conversation_history])
    # Use the LLM to summarize and extract relevant diagnoses
    prompt = (
        f"Below are past medical records. Extract and summarize any diagnoses or relevant medical conditions mentioned "
        f"that relate to the query: '{query}'.\n\nRecords:\n{combined_text}\n\nSummary:"
    )
    summary = llm.invoke([HumanMessage(content=prompt)])
    return summary