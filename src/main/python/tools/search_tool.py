from langchain.tools import Tool

def search_function(query: str) -> str:
    return f"Simulated search result for: {query}"

search_tool = Tool(
    name="SimpleSearch",
    func=search_function,
    description="Useful for general information queries."
)