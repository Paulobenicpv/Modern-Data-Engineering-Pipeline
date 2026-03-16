import pandas as pd
import requests

def extract_sales_api():
    url = "https://dummyjson.com/products"
    response = requests.get(url)
    data = response.json()

    df = pd.DataFrame(data["products"])
    df.to_csv("data/raw/products.csv", index=False)

    print("Dados extraídos com sucesso")


if __name__ == "__main__":
    extract_sales_api()