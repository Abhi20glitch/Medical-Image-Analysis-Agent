from src.database import SQLiteMemory
from datetime import datetime

# Initialize Memory
memory = SQLiteMemory()

def save_conversation(memory, user_id, conversation):
    memory.store({
        "thread_id": user_id,
        "content": conversation,
        "metadata": {"timestamp": datetime.now().isoformat()}
    })

def retrieve_conversation(memory, user_id):
    return memory.get_by_thread_id(user_id)