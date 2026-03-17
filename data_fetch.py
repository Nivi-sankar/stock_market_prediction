# data_fetch.py
import yfinance as yf
import pandas as pd

def get_stock_data(ticker):
    """
    Fetch historical stock data for the last 2 years with daily interval.
    Returns a DataFrame with Date as index.
    """
    df = yf.download(ticker, period="2y", interval="1d")
    df.index = pd.to_datetime(df.index)  # ensure index is datetime
    df = df[['Open', 'High', 'Low', 'Close', 'Volume']]  # keep relevant columns
    return df
