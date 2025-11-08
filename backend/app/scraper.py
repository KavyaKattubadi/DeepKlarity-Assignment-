import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse

def validate_wikipedia_url(url: str) -> bool:
    try:
        parsed = urlparse(url)
        return parsed.netloc.endswith("wikipedia.org")
    except Exception:
        return False

def scrape_wikipedia(url: str) -> dict:
    if not validate_wikipedia_url(url):
        raise ValueError("URL must be a Wikipedia article URL")

    resp = requests.get(url, timeout=15)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    title_tag = soup.find(id="firstHeading")
    title = title_tag.get_text(strip=True) if title_tag else ""

    content_div = soup.find(id="mw-content-text")
    if not content_div:
        paragraphs = soup.find_all("p")
        text = "\n\n".join(p.get_text(strip=True) for p in paragraphs if p.get_text(strip=True))
        return {"title": title, "content": text}

    for element in content_div.select(".reference, sup, table, .thumb, .navbox, .infobox, script, style"):
        element.decompose()

    paragraphs = content_div.find_all(["p", "h2", "h3", "h4"])
    text_parts = []
    for p in paragraphs:
        text = p.get_text(separator=" ", strip=True)
        if text:
            text_parts.append(text)

    cleaned_text = "\n\n".join(text_parts)
    return {"title": title, "content": cleaned_text}