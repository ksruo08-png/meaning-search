import json
from pathlib import Path

from sentence_transformers import SentenceTransformer

items = json.loads(Path("data.json").read_text(encoding="utf-8"))
model = SentenceTransformer("all-MiniLM-L6-v2")

print("Creating embeddings...")
vectors = model.encode([i["title"] + ". " + i["text"] for i in items],
                       normalize_embeddings=True, show_progress_bar=True)


def search(query, site="", category="", after="", limit=5):
    scores = vectors @ model.encode(query, normalize_embeddings=True)
    results = []
    for index in scores.argsort()[::-1]:
        item = items[index]
        if site and item["site"] != site:
            continue
        if category and item["category"] != category:
            continue
        if after and item["date"] < after:
            continue
        results.append({**item, "score": round(float(scores[index]), 2)})
        if len(results) == limit:
            break
    return results


if __name__ == "__main__":
    while query := input("\nSearch (Enter to quit): ").strip():
        site = input("Site (Enter to skip): ").strip()
        category = input("Category (research paper / news, Enter to skip): ").strip()
        after = input("After date YYYY-MM-DD (Enter to skip): ").strip()
        results = search(query, site, category, after)
        for r in results:
            print(f"\n{r['score']}  {r['title']}\n      {r['date']} | {r['site']} | {r['url']}")
        if not results:
            print("No results. Try removing a filter.")