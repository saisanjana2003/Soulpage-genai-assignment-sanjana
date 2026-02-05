from langchain.memory import ConversationBufferMemory

class MemoryManager:
    """
    Manages conversation memory for the chatbot.
    Uses ConversationBufferMemory to maintain context across conversation turns.
    """

    def __init__(self):
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            output_key="output"
        )

    def get_memory(self):
        return self.memory

    def clear_memory(self):
        self.memory.clear()

    def get_conversation_history(self):
        return self.memory.load_memory_variables({})
