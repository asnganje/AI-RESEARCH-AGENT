import asyncio

from app.browser.extract import extract_webpage
from app.browser.search import search_web


async def collect_sources(query: str) -> list[dict[str, str]]:
    search_results = await search_web(query)
    extracted = await asyncio.gather(
        *(extract_webpage(result["url"]) for result in search_results)
    )

    sources: list[dict[str, str]] = []
    for result, content in zip(search_results, extracted, strict=True):
        if len(content.strip()) < 200:
            continue
        sources.append({
            **result,
            "content": content,
        })

    return sources
