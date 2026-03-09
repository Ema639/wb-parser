import pandas as pd


def save_catalog(products):
    df = pd.json_normalize(products)

    if df.empty:
        print("No products parsed")
        return

    df.to_excel("catalog.xlsx", index=False)


def save_filtered(products):
    df = pd.json_normalize(products)

    if df.empty:
        print("No products parsed")
        return

    filtered = df[
        (df["rating"] >= 4.5) &
        (df["price"] <= 10000) &
        (df["country"] == "Россия")
    ]

    filtered.to_excel("filtered_catalog.xlsx", index=False)