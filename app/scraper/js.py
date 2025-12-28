from playwright.sync_api import sync_playwright

def fetch_js_html_with_interactions(url: str):
    interactions = {
        "clicks": [],
        "scrolls": 0,
        "pages": [url]
    }

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, wait_until="networkidle", timeout=20000)

        # Scroll 3 times
        for _ in range(3):
            page.mouse.wheel(0, 3000)
            page.wait_for_timeout(1500)
            interactions["scrolls"] += 1

        # Try clicking "Load more" or tabs
        buttons = page.query_selector_all("button")
        for btn in buttons:
            text = btn.inner_text().lower()
            if "load" in text or "more" in text or "tab" in text:
                btn.click()
                interactions["clicks"].append(text[:30])
                page.wait_for_timeout(1500)
                break

        html = page.content()
        browser.close()

    return html, interactions
