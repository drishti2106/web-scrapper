
# Universal Website Scraper 

Built by **Drishti Agarwal** as part of the **Lyftr AI Full-Stack Assignment**.

This project is a universal website scraper that:
- Scrapes both static and JavaScript-rendered websites
- Performs basic interactions such as scrolling and clicking
- Extracts structured, section-aware JSON
- Provides a minimal frontend to view and download results

---

## Tech Stack

- **Language:** Python 3.10+
- **Backend:** FastAPI
- **Static Scraping:** httpx + BeautifulSoup
- **JS Rendering & Interactions:** Playwright
- **Frontend:** Jinja2 + Vanilla JavaScript
- **Server:** Uvicorn

---

## How to Run

Make sure Python 3.10+ is installed.

chmod +x run.sh
./run.sh

The server will start at: `http://localhost:8000`

---

## API Endpoints

### GET /healthz

Returns server health status.

**Example response:**

{
"status": "ok"
}

### POST /scrape

Scrapes the given URL and returns structured, section-aware JSON.

**Request body:**

{
"url": "https://example.com"
}

**Response includes:**
- Extracted metadata (title, description, language, canonical URL)
- Section-wise structured content
- Interaction details (scrolls, clicks, pages visited)
- Error information (if any)

---

## Frontend

Open the frontend in a browser at: `http://localhost:8000/`

**Frontend features:**
- URL input field
- Scrape button
- Section-wise JSON viewer
- Expandable section details
- Download full JSON result

---

## Tested URLs

- [https://en.wikipedia.org/wiki/Artificial_intelligence](https://en.wikipedia.org/wiki/Artificial_intelligence)  
  Mostly static content

- [https://vercel.com](https://vercel.com)  
  JavaScript-heavy marketing site with dynamic sections

- [https://news.ycombinator.com](https://news.ycombinator.com)  
  Scrolling and pagination-based content

---

## Known Limitations

- Scraping is limited to same-origin pages
- Click interaction logic is heuristic-based
- Some websites may block automation tools
- Frontend UI is intentionally minimal

---

## Notes

This project prioritizes:
- Correct and consistent JSON schema
- Static-first scraping with JS-rendering fallback
- Robust interaction handling
- Clear, maintainable code structure
