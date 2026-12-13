import asyncio

from app.browser.extract import extract_webpage
from app.browser.search import search_web


def collect_sources_sync(query: str) -> list[dict[str, str]]:
    return asyncio.run(collect_sources(query))


async def collect_sources(query: str) -> list[dict[str, str]]:
    search_results = await search_web(query)
    sources: list[dict[str, str]] = []
    for result in search_results:
        content = await extract_webpage(result["url"])
        if len(content.strip()) < 200:
            continue
        sources.append({
            **result,
            "content": content,
        })

    return sources
