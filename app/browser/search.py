from urllib.parse import urlparse

from bs4 import BeautifulSoup
from playwright.async_api import async_playwright

from app.config import settings


async def search_web(query: str) -> list[dict[str, str]]:
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch(
            headless=settings.playwright_headless
        )
        try:
            page = await browser.new_page(locale="en-US")
            await page.goto(
                "https://html.duckduckgo.com/html/",
                wait_until="domcontentloaded",
                timeout=30_000,
            )
            await page.fill('input[name="q"]', query)
            await page.click('input[type="submit"]')
            await page.wait_for_load_state("domcontentloaded")
            html = await page.content()
        finally:
            await browser.close()

    soup = BeautifulSoup(html, "lxml")
    results: list[dict[str, str]] = []

    for result in soup.select(".result"):
        if len(results) >= settings.max_search_results:
            break

        title_element = result.select_one(".result__a")
        snippet_element = result.select_one(".result__snippet")
        if title_element is None:
            continue

        title = title_element.get_text(" ", strip=True)
        url = title_element.get("href", "")
        snippet = (
            snippet_element.get_text(" ", strip=True)
            if snippet_element is not None
            else ""
        )

        if title and urlparse(url).netloc:
            results.append({
                "title": title,
                "url": url,
                "snippet": snippet,
            })

    return results
