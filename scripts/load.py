import pandas as pd

def load_data():
    df = pd.read_csv("data/processed/products_clean.csv")

    # salva resultado final
    df.to_csv("data/final_products.csv", index=False)

    print("\nPipeline executado com sucesso\n")

    print("Resultado final do dataset:\n")
    print(df.head(10))   # mostra as 10 primeiras linhas


if __name__ == "__main__":
    load_data()