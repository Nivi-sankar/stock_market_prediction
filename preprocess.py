import pandas as pd

def preprocess_data(df):
    df = df[['Date', 'Close']]
    df.dropna(inplace=True)
    df['Date'] = pd.to_datetime(df['Date'])
    return df
# preprocess.py
def preprocess_data(df):
    """
    Keep only 'Close' column and ensure datetime index.
    """
    df = df[['Close']].copy()       # keep only Close
    df.index = pd.to_datetime(df.index)  # ensure datetime index
    return df
