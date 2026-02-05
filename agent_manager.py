from langchain.agents import initialize_agent, AgentType
from langchain_groq import ChatGroq
from memory_manager import MemoryManager
from knowledge_tools import KnowledgeTools

class AgentManager:
    def __init__(self, temperature=0.3):
        self.memory_manager = MemoryManager()
        self.knowledge_tools = KnowledgeTools()

        self.llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=temperature
        )

        self.tools = self.knowledge_tools.get_tools()

        self.agent_executor = initialize_agent(
            tools=self.tools,
            llm=self.llm,
            agent=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION,
            memory=self.memory_manager.get_memory(),
            verbose=True,
            handle_parsing_errors=True
        )

    def get_response(self, user_input):
        response = self.agent_executor.run(user_input)
        return response

    def clear_conversation(self):
        self.memory_manager.clear_memory()
