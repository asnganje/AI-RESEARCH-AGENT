from bs4 import BeautifulSoup
from playwright.async_api import async_playwright


async def extract_webpage(url: str, max_characters: int = 12_000) -> str:
    if not url or not url.startswith(("http://", "https://")):
        return ""

    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch(headless=True)
        try:
            page = await browser.new_page()
            await page.goto(
                url,
                wait_until="domcontentloaded",
                timeout=30_000,
            )
            html = await page.content()
        except Exception:
            return ""
        finally:
            await browser.close()

    soup = BeautifulSoup(html, "lxml")
    for element in soup.select("script, style, nav, header, footer, aside, form"):
        element.decompose()

    text = soup.get_text(" ", strip=True)
    return " ".join(text.split())[:max_characters]