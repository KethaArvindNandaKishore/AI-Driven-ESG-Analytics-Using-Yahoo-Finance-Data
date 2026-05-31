import pandas as pd


def clean_data(df):
    df = df.copy()

    numeric_cols = [
        "MarketCap",
        "Revenue",
        "ProfitMargin",
        "DebtToEquity",
        "Beta",
        "StockReturn",
    ]

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df.fillna(df.mean(numeric_only=True), inplace=True)

    return df