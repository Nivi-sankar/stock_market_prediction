import streamlit as st
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="Real-Time Stock App", layout="wide")

# ------------------ TITLE ------------------
st.title("📈 Real-Time Stock Price App")
st.write("Track live stock prices with basic analysis")

# ------------------ SIDEBAR ------------------
st.sidebar.header("🔎 Select Stock")

stock_list = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "META", "NFLX"]
symbol = st.sidebar.selectbox("Choose Stock Symbol", stock_list)

period = st.sidebar.selectbox(
    "Select Time Period",
    ["1mo", "3mo", "6mo", "1y", "2y", "5y"]
)

# ------------------ FETCH DATA ------------------
@st.cache_data(ttl=300)
def load_data(symbol, period):
    stock = yf.Ticker(symbol)
    df = stock.history(period=period)
    return df

data = load_data(symbol, period)

# ------------------ CHECK DATA ------------------
if data.empty or len(data) < 2:
    st.error("Not enough data available for this stock.")
else:
    # ------------------ METRICS ------------------
    latest_price = data["Close"].iloc[-1]
    prev_price = data["Close"].iloc[-2]

    price_change = latest_price - prev_price
    percent_change = (price_change / prev_price) * 100
    volume = int(data["Volume"].iloc[-1])

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "💰 Current Price",
        f"${latest_price:.2f}",
        f"{price_change:+.2f}"
    )
    col2.metric(
        "📊 % Change",
        f"{percent_change:.2f}%",
        f"{percent_change:+.2f}%"
    )
    col3.metric("📦 Volume", f"{volume:,}")

    # ------------------ PRICE CHART ------------------
    st.subheader(f"📉 {symbol} Price Chart")

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(data.index, data["Close"], label="Close Price")
    ax.set_xlabel("Date")
    ax.set_ylabel("Price")
    ax.legend()
    ax.grid(True)

    st.pyplot(fig)

    # ------------------ RAW DATA ------------------
    with st.expander("📄 View Raw Data"):
        st.dataframe(data.tail(20))