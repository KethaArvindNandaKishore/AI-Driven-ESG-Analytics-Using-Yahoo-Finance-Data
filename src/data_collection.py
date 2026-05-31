import yfinance as yf
import pandas as pd


def get_company_data(tickers):
    all_data = []

    for ticker in tickers:
        stock = yf.Ticker(ticker)

        try:
            info = stock.info
            hist = stock.history(period="1y")

            if hist.empty:
                continue

            start_price = hist["Close"].iloc[0]
            end_price = hist["Close"].iloc[-1]
            stock_return = ((end_price - start_price) / start_price) * 100

            data = {
                "Ticker": ticker,
                "Company": info.get("longName", ticker),
                "Sector": info.get("sector", "Unknown"),
                "MarketCap": info.get("marketCap", None),
                "Revenue": info.get("totalRevenue", None),
                "ProfitMargin": info.get("profitMargins", None),
                "DebtToEquity": info.get("debtToEquity", None),
                "Beta": info.get("beta", None),
                "StockReturn": stock_return,
            }

            all_data.append(data)

        except Exception as e:
            print(f"Error collecting data for {ticker}: {e}")

    return pd.DataFrame(all_data)