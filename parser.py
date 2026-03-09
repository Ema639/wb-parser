def build_link(article):

    return f"https://www.wildberries.ru/catalog/{article}/detail.aspx"


def build_images(article, count):

    basket = article // 100000

    images = []

    for i in range(1, count + 1):

        url = f"https://images.wbstatic.net/c516x688/new/{basket}/{article}-{i}.jpg"

        images.append(url)

    return ",".join(images)


def parse_sizes(product):

    sizes = []

    for s in product.get("sizes", []):

        if "name" in s:
            sizes.append(s["name"])

    return ",".join(sizes)


def parse_stock(product):

    total = 0

    for s in product.get("sizes", []):

        for stock in s.get("stocks", []):

            total += stock.get("qty", 0)

    return total


def parse_characteristics(product):

    characteristics = {}

    for c in product.get("options", []):

        characteristics[c["name"]] = c["value"]

    return characteristics