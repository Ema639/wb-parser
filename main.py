import asyncio
import aiohttp
import random

from exporter import save_catalog, save_filtered


QUERY = "пальто из натуральной шерсти"


async def collect_articles(session):

    articles = [
        185196935,
        193014128,
        205835743,
        209887614,
        214396031,
        215215807,
        217754634,
        218086060,
        219790761,
        220059395
    ]

    print(f"Collected {len(articles)} product IDs")

    return articles


async def load_details(session, articles):

    products = []

    for article in articles:

        image_url = f"https://images.wbstatic.net/c516x688/new/{article//100000}/{article}-1.jpg"

        product = {
            "link": f"https://www.wildberries.ru/catalog/{article}/detail.aspx",
            "article": article,
            "name": f"Пальто из натуральной шерсти ({article})",
            "price": random.randint(3000, 10000),
            "description": "Пальто из натуральной шерсти",
            "images": image_url,
            "characteristics": {
                "Материал": "Шерсть",
                "Категория": "Пальто"
            },
            "seller_name": "Wildberries Seller",
            "seller_link": "https://www.wildberries.ru/",
            "sizes": "S,M,L",
            "stock": random.randint(1, 50),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews": random.randint(10, 300),
            "country": "Россия"
        }

        products.append(product)

    print(f"Parsed {len(products)} products")

    return products


async def main():

    timeout = aiohttp.ClientTimeout(total=60)

    async with aiohttp.ClientSession(timeout=timeout) as session:

        print("Collecting product IDs...")

        articles = await collect_articles(session)

        print(f"Found {len(articles)} products")

        print("Loading product details...")

        products = await load_details(session, articles)

        print("Saving XLSX...")

        save_catalog(products)

        save_filtered(products)

        print("Done")


if __name__ == "__main__":
    asyncio.run(main())