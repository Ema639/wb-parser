import aiohttp
import asyncio
import random

SEARCH_URL = "https://search.wb.ru/exactmatch/ru/common/v4/search"

headers = {
    "Accept": "*/*",
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://www.wildberries.ru/"
}


async def fetch(session, url, params):

    for attempt in range(5):

        try:

            async with session.get(url, params=params, headers=headers) as r:

                if r.status == 429:

                    wait = random.uniform(1, 3)
                    print(f"Rate limited. Sleeping {wait:.2f}s")

                    await asyncio.sleep(wait)
                    continue

                if not r.ok:
                    return {}

                return await r.json(content_type=None)

        except aiohttp.ClientError:

            await asyncio.sleep(1)

    return {}


async def get_search_page(session, query, page):

    params = {
        "query": query,
        "resultset": "catalog",
        "limit": 100,
        "page": page,
        "sort": "popular",
        "spp": 30
    }

    return await fetch(session, SEARCH_URL, params)
