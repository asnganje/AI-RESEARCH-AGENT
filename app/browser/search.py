import asyncio

from ddgs import DDGS
from ddgs.exceptions import DDGSException

try:
    from app.config import settings as _app_settings
except ImportError:
    _app_settings = None

MAX_SEARCH_RESULTS: int = getattr(_app_settings, "max_search_results", 5)


def _run_ddgs(query: str, region: str, max_results: int) -> list[dict[str, str]]:
    raw = DDGS().text(query, region=region, max_results=max_results) or []
    results: list[dict[str, str]] = []
    for item in raw:
        url = str(item.get("href", "") or "").strip()
        title = str(item.get("title", "") or "").strip()
        snippet = str(item.get("body", "") or "").strip()
        if title and url.startswith("http"):
            results.append({
                "title": title,
                "url": url,
                "snippet": snippet,
            })
    return results


def _sync_search(query: str, max_results: int) -> list[dict[str, str]]:
    for region in ("us-en", "wt-wt"):
        try:
            results = _run_ddgs(query, region=region, max_results=max_results)
            if results:
                return results
        except DDGSException:
            continue
    return []


async def search_web(
    query: str,
    *,
    max_results: int = MAX_SEARCH_RESULTS,
) -> list[dict[str, str]]:
    return await asyncio.to_thread(_sync_search, query, max_results)