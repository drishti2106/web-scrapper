from fastapi import FastAPI, HTTPException
from app.scraper.static import fetch_static_html
from app.scraper.utils import extract_meta
from app.scraper.sections import parse_sections
#from app.scraper.js import fetch_js_html
from app.scraper.utils import needs_js
from app.scraper.js import fetch_js_html_with_interactions
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request


app = FastAPI()

templates = Jinja2Templates(directory="app/templates")

@app.get("/healthz")
def health():
    return {"status": "ok"}

from datetime import datetime

@app.post("/scrape")
def scrape(payload: dict):
    url = payload.get("url")

    if not url:
        raise HTTPException(status_code=400, detail="url is required")

    html = fetch_static_html(url)
    meta = extract_meta(html)
    sections = parse_sections(html, url)

    interactions = {
        "clicks": [],
        "scrolls": 0,
        "pages": [url]
    }

    if needs_js(sections):
        html, interactions = fetch_js_html_with_interactions(url)
        sections = parse_sections(html, url)



    return {
        "result": {
            "url": url,
            "scrapedAt": datetime.utcnow().isoformat() + "Z",
            "meta": meta,
            "sections": sections,
            "interactions": interactions,
            "errors": []
        }
    }

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
