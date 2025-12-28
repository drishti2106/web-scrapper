from bs4 import BeautifulSoup
from urllib.parse import urljoin

def parse_sections(html: str, base_url: str):
    soup = BeautifulSoup(html, "lxml")
    sections = []

    # Prefer semantic containers
    candidates = soup.find_all(["header", "main", "section", "footer", "nav"])

    # Fallback: whole body
    if not candidates and soup.body:
        candidates = [soup.body]

    for idx, elem in enumerate(candidates):
        text = elem.get_text(" ", strip=True)

        if not text:
            continue

        section = {
            "id": f"section-{idx}",
            "type": "section",
            "label": text.split()[:5],
            "sourceUrl": base_url,
            "content": {
                "headings": [h.get_text(strip=True) for h in elem.find_all(["h1","h2","h3"])],
                "text": text,
                "links": [
                    {
                        "text": a.get_text(strip=True),
                        "href": urljoin(base_url, a.get("href"))
                    }
                    for a in elem.find_all("a", href=True)
                ],
                "images": [
                    {
                        "src": urljoin(base_url, img.get("src")),
                        "alt": img.get("alt","")
                    }
                    for img in elem.find_all("img", src=True)
                ],
                "lists": [
                    [li.get_text(strip=True) for li in ul.find_all("li")]
                    for ul in elem.find_all(["ul","ol"])
                ],
                "tables": []
            },
            "rawHtml": str(elem)[:1000],
            "truncated": len(str(elem)) > 1000
        }

        sections.append(section)

    return sections
