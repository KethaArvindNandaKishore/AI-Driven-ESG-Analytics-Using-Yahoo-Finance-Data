from sklearn.preprocessing import MinMaxScaler
import numpy as np


def create_scores(df):
    df = df.copy()

    scaler = MinMaxScaler(feature_range=(0, 100))

    df["ProfitScore"] = scaler.fit_transform(df[["ProfitMargin"]])
    df["ReturnScore"] = scaler.fit_transform(df[["StockReturn"]])

    # Lower debt is better
    df["DebtScore"] = 100 - scaler.fit_transform(df[["DebtToEquity"]])

    # Since Yahoo ESG data is not always available, we create estimated ESG score
    df["EstimatedESGScore"] = (
        0.4 * df["ProfitScore"]
        + 0.3 * df["DebtScore"]
        + 0.2 * df["ReturnScore"]
        + 0.1 * (100 - abs(df["Beta"] - 1) * 20)
    )

    df["EstimatedESGScore"] = np.clip(df["EstimatedESGScore"], 0, 100)

    df["FinalScore"] = (
        0.4 * df["EstimatedESGScore"]
        + 0.3 * df["ProfitScore"]
        + 0.2 * df["ReturnScore"]
        + 0.1 * df["DebtScore"]
    )

    df = df.sort_values(by="FinalScore", ascending=False)

    return df