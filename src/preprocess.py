import pandas as pd
from sklearn.preprocessing import StandardScaler

def preprocess_data(df):
    X = df.drop("price", axis=1)
    y = df["price"]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    processed_df = pd.DataFrame(X_scaled, columns=X.columns)
    processed_df["price"] = y.values

    print("Data Preprocessed Successfully")
    return processed_df

if __name__ == "__main__":
    df = pd.read_csv("data/raw_data.csv")
    processed_df = preprocess_data(df)
    print(processed_df.head())
