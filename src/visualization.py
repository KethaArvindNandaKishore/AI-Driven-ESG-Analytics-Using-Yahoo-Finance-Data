import plotly.express as px


def score_bar_chart(df):
    fig = px.bar(
        df,
        x="Ticker",
        y="FinalScore",
        color="Sector",
        title="Company ESG Performance Ranking",
        text="FinalScore",
    )
    return fig


def esg_vs_return_chart(df):
    fig = px.scatter(
        df,
        x="EstimatedESGScore",
        y="StockReturn",
        size="MarketCap",
        color="Sector",
        hover_name="Company",
        title="ESG Score vs Stock Return",
    )
    return fig


def profit_vs_debt_chart(df):
    fig = px.scatter(
        df,
        x="DebtToEquity",
        y="ProfitMargin",
        color="Sector",
        hover_name="Company",
        title="Profit Margin vs Debt-to-Equity",
    )
    return fig