import sqlite3
import pandas as pd

def store_data(df):
    conn = sqlite3.connect("database/pipeline.db")
    df.to_sql("housing_data", conn, if_exists="replace", index=False)
    conn.close()
    print("Data Stored in Database")

if __name__ == "__main__":
    df = pd.read_csv("data/raw_data.csv")
    store_data(df)
