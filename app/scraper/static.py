import httpx

def fetch_static_html(url: str) -> str:
    with httpx.Client(timeout=10, follow_redirects=True) as client:
        response = client.get(url)
        response.raise_for_status()
        return response.text
