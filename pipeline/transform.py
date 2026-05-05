import pandas as pd

def transform_data(df):
    df.columns = df.columns.str.lower().str.strip().str.replace(" ", "_")

    df["order_date"] = pd.to_datetime(df["order_date"]).dt.date
    df["quantity"] = df["quantity"].fillna(0).astype(int)
    df["price"] = df["price"].fillna(0).astype(float)
    df["revenue"] = df["quantity"] * df["price"]

    df = df.drop_duplicates(subset=["order_id"])

    return df