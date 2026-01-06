import requests
from urllib.parse import urlparse
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

# known good technical domains
TRUSTED_DOMAINS = [
    "engineering",
    "mechanical",
    "diagram",
    "symbols",
    "wikipedia",
    "research",
    "edu",
    "org"
]

def discover_sources(keyword, max_pages=5):
    sources = []

    query = f"{keyword} mechanical engineering symbol diagram"
    url = f"https://www.bing.com/search?q={query}"

    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        for link in soup.select("a[href]"):
            href = link["href"]

            if not href.startswith("http"):
                continue

            domain = urlparse(href).netloc

            # filter spam / low quality
            if any(term in domain for term in TRUSTED_DOMAINS):
                sources.append({
                    "keyword": keyword,
                    "page_url": href,
                    "domain": domain
                })

            if len(sources) >= max_pages:
                break

    except Exception as e:
        print(f"[WARN] Source discovery failed for '{keyword}': {e}")

    return sources
