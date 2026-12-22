import os

from dotenv import load_dotenv
from tavily import TavilyClient

from emailproject.models import WebResearch, WebSearchResult
from emailproject.state import ResearchState


def research_node(state: ResearchState) -> dict[str, WebResearch]:
    query = state["query"]
    normalized_query = query.strip()
    if not normalized_query:
        raise ValueError("Search query must not be empty.")

    load_dotenv()
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise RuntimeError("Set TAVILY_API_KEY in your .env file before web searching.")

    client = TavilyClient(api_key=api_key)
    response = client.search(
        query=normalized_query,
        search_depth="basic",
        max_results=5,
        include_answer=False,
        include_raw_content=False,
    )
    results = [WebSearchResult.model_validate(item) for item in response["results"]]
    return {"research": WebResearch(query=normalized_query, results=results)}
