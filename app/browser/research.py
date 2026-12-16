import asyncio

from app.browser.extract import extract_webpage
from app.browser.search import search_web


def collect_sources_sync(query: str) -> list[dict[str, str]]:
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return asyncio.run(collect_sources(query))
    raise RuntimeError(
        "collect_sources_sync() cannot be called while an event loop is already running; "
        "await collect_sources() instead."
    )


async def collect_sources(query: str) -> list[dict[str, str]]:
    search_results = await search_web(query)
    sources: list[dict[str, str]] = []

    for result in search_results:
        url = str(result.get("url", "") or "").strip()
        if not url:
            continue

        content = await extract_webpage(url)
        if len(content.strip()) < 200:
            continue

        sources.append({
            **result,
            "content": content,
        })

    return sources