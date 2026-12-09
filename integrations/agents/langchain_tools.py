"""LangChain reference adapter. Never bind a paid-start action to the model."""
from langchain_core.tools import tool
from agent_review import preflight, review_tool

def build_tools(approved_snapshot=None):
    @tool
    def metraskeld_preflight(quote_json: str) -> str:
        """Check basic structure and currency of supplier quotes offline. Does not compare prices or start a paid run."""
        return preflight(quote_json)
    tools = [metraskeld_preflight]
    if approved_snapshot is not None:
        tools.append(tool(review_tool(approved_snapshot)))
    return tools
