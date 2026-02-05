from langchain_core.tools import Tool
from pydantic import BaseModel   # 🚨 THIS IS CRITICAL

class WikiArgs(BaseModel):
    query: str

def wikipedia_search(query: str) -> str:
    return f"Fake Wikipedia result for: {query}"

class KnowledgeTools:
    def get_tools(self):
        wikipedia_tool = Tool(
            name="wikipedia_search",
            description="Search Wikipedia for factual information",
            func=wikipedia_search,
            args_schema=WikiArgs   # 🚨 CLASS ONLY, NO ()
        )
        return [wikipedia_tool]
