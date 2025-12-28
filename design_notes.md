# Design Notes

This document explains the design decisions and implementation strategies used in the Universal Website Scraper.

---

## Static vs JS Fallback

**Strategy:**  
The scraper follows a static-first approach. HTML is first fetched using `httpx` and parsed using BeautifulSoup.  
If the extracted content appears insufficient (based on low text volume across parsed sections), the scraper falls back to JavaScript rendering using Playwright.

This approach ensures better performance for static sites while still supporting modern JS-heavy websites.

---

## Wait Strategy for JS

- [x] Network idle
- [ ] Fixed sleep
- [ ] Explicit selector waits

**Details:**  
When using Playwright, the page waits until the `networkidle` state after navigation. This ensures that most dynamic resources and scripts have finished loading before HTML extraction.

---

## Click & Scroll Strategy

**Click flows implemented:**
- Attempts a single click on buttons containing keywords such as `load`, `more`, or `tab`.

**Scroll / pagination approach:**
- Performs three vertical scroll operations using mouse wheel actions to trigger lazy-loaded or infinite-scroll content.

**Stop conditions:**
- Maximum of 3 scroll actions.
- Maximum of 1 click attempt per page.
- Fixed timeout to avoid indefinite waits.
