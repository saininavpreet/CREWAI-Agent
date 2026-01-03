# import requests
# from bs4 import BeautifulSoup
# from urllib.parse import urljoin


# def search_images(keyword, max_images=10):
#     query = keyword.replace(" ", "+")
#     search_url = f"https://duckduckgo.com/html/?q={query}+engineering+symbol"

#     headers = {
#         "User-Agent": "Mozilla/5.0"
#     }

#     response = requests.get(search_url, headers=headers, timeout=10)
#     soup = BeautifulSoup(response.text, "html.parser")

#     results = []

#     for img in soup.find_all("img"):
#         src = img.get("src")
#         if not src:
#             continue

#         if not src.startswith("http"):
#             src = urljoin(search_url, src)

#         results.append({
#             "keyword": keyword,
#             "image_url": src,
#             "source_page": search_url,
#             "source_domain": "duckduckgo.com"
#         })

#         if len(results) >= max_images:
#             break

#     return results

import requests
from bs4 import BeautifulSoup
import time
import urllib.parse

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def is_relevant_mechanical(context_text):
    text = context_text.lower()

    # ❌ strong reject (animals, logos)
    blocked_words = [
        "animal", "dog", "cat", "bird", "wildlife",
        "logo", "wallpaper", "art", "nature"
    ]

    for word in blocked_words:
        if word in text:
            return False

    # ✅ soft allow (at least ONE should match)
    allow_words = [
        "symbol", "diagram", "drawing",
        "schematic", "mechanical",
        "engineering", "p&id", "gd&t"
    ]

    # if no context given, allow (important!)
    if text.strip() == "":
        return True

    return any(word in text for word in allow_words)


def search_images(keyword, max_images=8):
    results = []

    query = f"{keyword} mechanical engineering symbol diagram"
    query = urllib.parse.quote(query)

    url = f"https://www.bing.com/images/search?q={query}&form=HDRSC2"

    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")

    imgs = soup.find_all("img")

    for img in imgs:
        if len(results) >= max_images:
            break

        img_url = img.get("src") or img.get("data-src")
        alt_text = img.get("alt", "")

        if not img_url:
            continue

        if not img_url.startswith("http"):
            continue

        if not is_relevant_mechanical(alt_text):
            continue

        results.append({
            "image_url": img_url,
            "context": alt_text
        })

    time.sleep(1)
    return results
