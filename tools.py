import os
import requests
from bs4 import BeautifulSoup
from langchain.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
from dotenv import load_dotenv
from rich import print

@tool
def web_search(query: str)->str:
    """
        Used to search the web for recent and reliable information on a topic.
        Returns Titles, Urls and snippets.
    """
    return DuckDuckGoSearchAPIWrapper().results(query, max_results=5)

@tool
def scrape_url(url: str)->str:
    """
        Scrape and return the clean text content from a given URL for deeper reading.
    """
    try: 
        resp= requests.get(url, timeout= 8, headers = {"User-Agent":"Mozilla/5.0"})
        # Detect common anti-bot pages
        lower = resp.text.lower()
        blocked = [
            "just a moment",
            "enable javascript",
            "cf-browser-verification",
            "cloudflare",
            "access denied",
        ]

        if any(x in lower for x in blocked):
            return "This website blocks automated scraping."
        soup= BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()
        return soup.get_text(separator=" ",strip=True)[:3000]
    except Exception as e:
        return f"Unable to scrape the URL: {e}"
