def preprocess_data(df):
    df = df[['Date', 'Close']]
    df.dropna(inplace=True)
    return df