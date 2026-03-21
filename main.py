import asyncio
import aiohttp

from api import get_search_page
from parser import build_link, build_images, parse_sizes, parse_stock
from exporter import save_catalog, save_filtered


QUERY = "пальто из натуральной шерсти"
MAX_PAGES = 5


async def collect_products(session):

    products = []

    for page in range(1, MAX_PAGES + 1):

        print(f"Fetching search page {page}...")

        data = await get_search_page(session, QUERY, page)

        raw = data.get("products", [])

        if not raw:
            break

        for p in raw:

            sizes = p.get("sizes", [])
            price_obj = sizes[0]["price"] if sizes and "price" in sizes[0] else {}
            price = price_obj.get("product", 0) // 100
            price_original = price_obj.get("basic", 0) // 100

            product = {
                "link": build_link(p["id"]),
                "article": p["id"],
                "name": p.get("name", ""),
                "price": price,
                "price_original": price_original,
                "description": "",
                "images": build_images(p["id"], p.get("pics", 1)),
                "characteristics": {},
                "seller_name": p.get("supplier", p.get("brand", "")),
                "seller_link": f"https://www.wildberries.ru/seller/{p.get('supplierId', '')}",
                "sizes": parse_sizes(p),
                "stock": p.get("totalQuantity", parse_stock(p)),
                "rating": p.get("reviewRating", p.get("rating", 0)),
                "reviews": p.get("feedbacks", 0),
                "country": "",
            }

            products.append(product)

        print(f"  → got {len(raw)} products (total: {len(products)})")

    print(f"Collected {len(products)} products")

    return products


async def main():

    timeout = aiohttp.ClientTimeout(total=60)

    async with aiohttp.ClientSession(timeout=timeout) as session:

        print("Collecting products...")

        products = await collect_products(session)

        print("Saving XLSX...")

        save_catalog(products)

        save_filtered(products)

        print("Done")


if __name__ == "__main__":
    asyncio.run(main())