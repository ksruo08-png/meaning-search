\# MeaningSearch



Search engine in Python that finds research papers and tech news by meaning.



\## Features

\- Own embedding search (all-MiniLM-L6-v2, cosine similarity)

\- Filters for site, category and date

\- AI answer with source citations (Gemini), with a fallback model

\- FastAPI backend and web interface



\## Run it (Python 3.12)

1\. python -m pip install sentence-transformers requests feedparser numpy fastapi uvicorn google-genai

2\. python collect.py

3\. $env:GEMINI\_API\_KEY="your-key"

4\. python -m uvicorn api:app --port 8002

5\. Open http://127.0.0.1:8002

