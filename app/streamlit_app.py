import sys
import os
import streamlit as st
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.data_collection import get_company_data
from src.preprocessing import clean_data
from src.scoring import create_scores
from src.visualization import (
    score_bar_chart,
    esg_vs_return_chart,
    profit_vs_debt_chart,
)

st.set_page_config(
    page_title="AI-Driven ESG Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("AI-Driven ESG Analytics for Corporate Performance Evaluation")
st.write("Using Yahoo Finance data to rank companies based on financial and ESG-style indicators.")

st.sidebar.header("Enter Company Tickers")

tickers_input = st.sidebar.text_input(
    "Example: AAPL, MSFT, TSLA, NVDA, GOOGL",
    "AAPL, MSFT, TSLA, NVDA, GOOGL"
)

tickers = [ticker.strip().upper() for ticker in tickers_input.split(",")]

if st.sidebar.button("Run Analysis"):

    with st.spinner("Collecting Yahoo Finance data..."):
        raw_df = get_company_data(tickers)

    if raw_df.empty:
        st.error("No data found. Please check your tickers.")
    else:
        clean_df = clean_data(raw_df)
        final_df = create_scores(clean_df)

        st.success("Analysis completed!")

        st.subheader("Company Ranking Table")

        display_cols = [
            "Ticker",
            "Company",
            "Sector",
            "ProfitMargin",
            "DebtToEquity",
            "StockReturn",
            "EstimatedESGScore",
            "FinalScore",
        ]

        st.dataframe(final_df[display_cols], use_container_width=True)

        best_company = final_df.iloc[0]

        st.subheader("Best Company Based on Final Score")
        st.metric(
            label=f"{best_company['Company']} ({best_company['Ticker']})",
            value=round(best_company["FinalScore"], 2)
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("ESG Score", round(best_company["EstimatedESGScore"], 2))

        with col2:
            st.metric("Stock Return %", round(best_company["StockReturn"], 2))

        with col3:
            st.metric("Profit Score", round(best_company["ProfitScore"], 2))

        st.subheader("Charts")

        st.plotly_chart(score_bar_chart(final_df), use_container_width=True)
        st.plotly_chart(esg_vs_return_chart(final_df), use_container_width=True)
        st.plotly_chart(profit_vs_debt_chart(final_df), use_container_width=True)

        csv = final_df.to_csv(index=False)

        st.download_button(
            label="Download Results as CSV",
            data=csv,
            file_name="esg_company_ranking.csv",
            mime="text/csv"
        )

else:
    st.info("Enter tickers in the sidebar and click Run Analysis.")