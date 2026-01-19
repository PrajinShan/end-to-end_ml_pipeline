import pandas as pd

def ingest_data(path):
    df = pd.read_csv(path)
    print("Data Ingested Successfully")
    return df

if __name__ == "__main__":
    df = ingest_data("data/raw_data.csv")
    print(df.head())
