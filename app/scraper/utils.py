from bs4 import BeautifulSoup

def extract_meta(html: str):
    soup = BeautifulSoup(html, "lxml")

    # title
    title = ""
    if soup.title and soup.title.string:
        title = soup.title.string.strip()

    # description
    description = ""
    desc_tag = soup.find("meta", attrs={"name": "description"})
    if desc_tag and desc_tag.get("content"):
        description = desc_tag.get("content").strip()

    # language
    language = ""
    if soup.html and soup.html.get("lang"):
        language = soup.html.get("lang")

    # canonical
    canonical = None
    canon_tag = soup.find("link", rel="canonical")
    if canon_tag and canon_tag.get("href"):
        canonical = canon_tag.get("href")

    return {
        "title": title,
        "description": description,
        "language": language,
        "canonical": canonical
    }

def needs_js(sections):
    total_text = sum(len(s["content"]["text"]) for s in sections)
    return total_text < 300
