import pandas as pd

def transform_sales():
    df = pd.read_csv("data/raw/products.csv")

    df = df[["id", "title", "price", "category", "stock"]]

    df.to_csv("data/processed/products_clean.csv", index=False)

    print("Dados transformados com sucesso")


if __name__ == "__main__":
    transform_sales()