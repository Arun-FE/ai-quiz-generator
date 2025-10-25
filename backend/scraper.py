# scraper.py
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse

def scrape_wikipedia(url: str):
    """
    Fetches the Wikipedia article and returns (title, cleaned_text).
    Raises exception if not reachable or not a wikipedia url.
    """
    parsed = urlparse(url)
    if "wikipedia.org" not in parsed.netloc:
        raise ValueError("URL must be a Wikipedia article URL.")

    resp = requests.get(url, headers={"User-Agent": "ai-quiz-generator/1.0"})
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    # Title
    title_tag = soup.find(id="firstHeading")
    title = title_tag.get_text(strip=True) if title_tag else ""

    # Main content
    content_div = soup.find(id="mw-content-text")
    if content_div is None:
        # fallback to article content
        content_div = soup.find("div", {"class": "mw-parser-output"})

    if not content_div:
        raise ValueError("Could not find main article content.")

    # Remove tables, sup (references), edit links, and nav boxes
    for tag in content_div.find_all(["table", "sup", "style", "script", "aside", "img"]):
        tag.decompose()

    # Collect paragraphs
    paragraphs = []
    for p in content_div.find_all("p"):
        text = p.get_text(strip=True)
        if text:
            paragraphs.append(text)

    clean_text = "\n\n".join(paragraphs)
    return title, clean_text
