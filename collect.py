import json
import time
from pathlib import Path
from urllib.parse import urlparse

import feedparser
import requests

SOURCES = [
    ("research paper", "https://export.arxiv.org/api/query?search_query=cat:cs.AI&max_results=500&sortBy=submittedDate&sortOrder=descending"),
    ("news", "https://feeds.bbci.co.uk/news/technology/rss.xml"),
    ("news", "https://techcrunch.com/feed/"),
    ("news", "https://www.thehindu.com/sci-tech/technology/feeder/default.rss"),
]

items = {}
for category, source in SOURCES:
    try:
        response = requests.get(source, timeout=60)
        response.raise_for_status()
    except requests.RequestException as error:
        print("Skipped:", source, error)
        continue

    entries = feedparser.parse(response.content).entries
    for e in entries:
        date = e.get("published_parsed") or e.get("updated_parsed")
        if not (e.get("link") and e.get("title") and date):
            continue
        items[e.link] = {
            "title": " ".join(e.title.split()),
            "text": " ".join(e.get("summary", "").split())[:2000],
            "url": e.link,
            "site": urlparse(e.link).netloc.removeprefix("www."),
            "category": category,
            "date": time.strftime("%Y-%m-%d", date),
        }
    print(f"{len(entries)} entries from {urlparse(source).netloc}")

if not items:
    raise SystemExit("Nothing collected. Check your internet and try again.")

Path("data.json").write_text(json.dumps(list(items.values())), encoding="utf-8")
print(f"Saved {len(items)} items to data.json")