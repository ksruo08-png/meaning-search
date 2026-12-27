from fastapi import FastAPI, HTTPException

from search import search

app = FastAPI()


@app.get("/search")
def search_api(q: str, site: str = "", category: str = "", after: str = ""):
    if not q.strip():
        raise HTTPException(400, "Type something to search")
    return search(q, site, category, after)
from fastapi.responses import FileResponse


@app.get("/")
def home():
    return FileResponse("index.html")
from google import genai
client = genai.Client()


@app.get("/answer")
def answer(q: str, site: str = "", category: str = "", after: str = ""):
    results = search(q, site, category, after)
    if not results:
        return {"answer": ""}

    sources = "\n".join(
        f"[{n}] {r['title']}: {r['text'][:800]}" for n, r in enumerate(results, 1)
    )
    prompt = (
        "Answer the question in 3 sentences using only these sources. "
        "Cite them like [1]. If they don't answer it, say so.\n\n"
        f"Question: {q}\n\nSources:\n{sources}"
    )

    for name in ["gemini-3.8-flash", "gemini-3.5-flash-lite"]:
        try:
            response = client.models.generate_content(model=name, contents=prompt)
            return {"answer": response.text}
        except Exception as error:
            print(name, error)
    raise HTTPException(502, "AI answer failed")