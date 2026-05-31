# AI-Driven ESG Analytics for Corporate Performance Evaluation

This project uses Yahoo Finance data to evaluate companies based on financial performance and ESG-style indicators.

## Features

- Collects company data using Yahoo Finance
- Calculates stock return
- Calculates profitability score
- Calculates debt score
- Creates estimated ESG score
- Creates final company performance score
- Shows interactive dashboard using Streamlit
- Allows CSV download

## Technologies Used

- Python
- yfinance
- pandas
- scikit-learn
- Streamlit
- Plotly

## Run Locally

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app/streamlit_app.py