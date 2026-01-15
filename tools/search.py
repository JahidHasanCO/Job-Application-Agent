from typing import Literal, Dict, Any, List
from langchain_core.tools import tool
from tavily import TavilyClient
from config.settings import settings


@tool
def internet_search(
    query: str,
    max_results: int = 5,
    topic: Literal["general", "news", "finance"] = "general",
    include_raw_content: bool = False,
) -> List[Dict[str, Any]]:
    """
    Perform an internet search using Tavily.

    Use this tool when the user asks for real-time, up-to-date, or external
    information such as news, financial data, or general web knowledge.

    Args:
        query: The search query.
        max_results: Maximum number of search results to return.
        topic: The category of search (general, news, finance).
        include_raw_content: Whether to include raw page content.

    Returns:
        A list of search result objects from Tavily.
        
    Raises:
        RuntimeError: If TAVILY_API_KEY is not set in environment.
    """
    if not settings.TAVILY_API_KEY:
        raise RuntimeError("TAVILY_API_KEY is not set in the environment.")

    client = TavilyClient(api_key=settings.TAVILY_API_KEY)
    return client.search(
        query=query,
        max_results=max_results,
        include_raw_content=include_raw_content,
        topic=topic,
    )
