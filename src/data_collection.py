import yfinance as yf
import pandas as pd
import os


def collect_company_data(tickers):
    data = []

    for ticker in tickers:
        stock = yf.Ticker(ticker)
        info = stock.info

        company_data = {
            "ticker": ticker,
            "company_name": info.get("longName"),
            "sector": info.get("sector"),
            "industry": info.get("industry"),
            "market_cap": info.get("marketCap"),
            "revenue_growth": info.get("revenueGrowth"),
            "profit_margins": info.get("profitMargins"),
            "debt_to_equity": info.get("debtToEquity"),
            "return_on_equity": info.get("returnOnEquity"),
            "beta": info.get("beta"),
            "current_price": info.get("currentPrice")
        }

        data.append(company_data)

    return pd.DataFrame(data)


def save_raw_data(df, path="data/raw/company_data.csv"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Raw data saved to {path}")


if __name__ == "__main__":
    tickers = ["AAPL", "MSFT", "GOOGL", "TSLA", "NVDA"]

    df = collect_company_data(tickers)
    save_raw_data(df)

    print(df)