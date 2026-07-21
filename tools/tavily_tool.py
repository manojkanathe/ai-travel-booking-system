import os
import requests
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

client = TavilyClient(
    api_key=os.getenv("TAVILI_API_KEY")
)

def tavily_search(query):
    response = client.search(
        query = query,
        max_results = 5
    )
    
    results = []
    for i, r in enumerate(response["results"], 1):
        title = r.get("title", "No title")
        url = r.get("url", "No URL")
        snippet = r.get("snippet", "No snippet")
        # keep only the first 300 characters to avoid wall-of-text responses
        if(len(snippet) > 300):
            snippet = snippet[:300].rsplit(" ", 1)[0] + "..."

        results.append(f"{i}. **{title}**\n   {url}\n   {snippet}")

    return "\n\n".join(results)