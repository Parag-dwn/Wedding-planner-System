from langchain.tools import tool
from dotenv import load_dotenv
from tavily import TavilyClient
import logging
import requests

load_dotenv()

tavily_client = TavilyClient()


@tool
def search_web(topic: str) -> str:
    """Search the web for a given topic and return the results."""
    logging.info(f"Searching the web for topic: {topic}")
    return tavily_client.search(topic)

# @tool
# def search_web(topic: str) -> str:
#     """Search the web for information on a given topic using DuckDuckGo Instant Answer API.

#     This is a lightweight replacement for missing external clients and
#     provides a simple JSON-based instant answer where available.
#     """
#     logging.info(f"Searching the web for topic: {topic}")
#     try:
#         resp = requests.get(
#             "https://api.duckduckgo.com/",
#             params={"q": topic, "format": "json", "no_html": 1, "skip_disambig": 1},
#             timeout=10,
#         )
#         data = resp.json()
#         # Prefer abstract text if present
#         abstract = data.get("AbstractText")
#         if abstract:
#             return abstract

#         # Fallback: concatenate related topic texts
#         related = data.get("RelatedTopics", [])
#         snippets = []
#         for item in related:
#             if isinstance(item, dict):
#                 text = item.get("Text")
#                 if text:
#                     snippets.append(text)
#         if snippets:
#             return "\n---\n".join(snippets[:5])

#         # Last fallback: raw response
#         return resp.text
#     except Exception as e:
#         logging.error(f"search_web failed: {e}")
#         return f"Error during search: {e}"