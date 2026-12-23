import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from indicators import calculate_indicators, explain_signal, candle_label

st.set_page_config(page_title="Trading Signal Analyzer", layout="wide")
st.title("Trading Signal Analyzer")
st.caption("Educational analysis only. Not investment advice or live trading signals.")
st.info("Upload your own historical OHLC CSV. No live market feed or broker connection is included.")
upload = st.file_uploader("Choose a CSV with Date, Open, High, Low, Close (Volume optional)", type="csv")
if upload is None:
    st.write("Download the included sample_prices.csv to try the dashboard.")
    st.stop()
try:
    df = pd.read_csv(upload)
    df.columns = [c.strip().title() for c in df.columns]
    needed = {"Date", "Open", "High", "Low", "Close"}
    if not needed.issubset(df.columns):
        st.error("Missing columns: " + ", ".join(sorted(needed - set(df.columns))))
        st.stop()
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    for col in ["Open", "High", "Low", "Close"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["Date", "Open", "High", "Low", "Close"]).sort_values("Date").drop_duplicates("Date")
    df = df[(df[["Open", "High", "Low", "Close"]] > 0).all(axis=1)]
    df = df[(df["High"] >= df[["Open", "Close", "Low"]].max(axis=1)) & (df["Low"] <= df[["Open", "Close"]].min(axis=1))]
    if len(df) < 35:
        st.error("Please upload at least 35 valid price rows.")
        st.stop()
    df = calculate_indicators(df)
    last = df.iloc[-1]
    label, reason = explain_signal(last)
    a,b,c = st.columns(3)
    a.metric("Latest close", f"{last['Close']:.2f}")
    b.metric("RSI (14)", f"{last['RSI']:.1f}" if pd.notna(last['RSI']) else "N/A")
    c.metric("Signal", label)
    st.write("**Explanation:** " + reason)
    st.write("**Latest candle:** " + candle_label(last))
    fig = go.Figure()
    fig.add_trace(go.Candlestick(x=df['Date'], open=df['Open'], high=df['High'], low=df['Low'], close=df['Close'], name="Candles"))
    fig.add_trace(go.Scatter(x=df['Date'], y=df['SMA5'], name="5-period average"))
    fig.add_trace(go.Scatter(x=df['Date'], y=df['SMA10'], name="10-period average"))
    fig.update_layout(title="Price and moving averages", xaxis_rangeslider_visible=False)
    st.plotly_chart(fig, use_container_width=True)
    st.line_chart(df.set_index('Date')[["RSI"]])
    st.line_chart(df.set_index('Date')[["MACD", "MACD_Signal"]])
    st.dataframe(df.tail(15), use_container_width=True)
except Exception as exc:
    st.error("Could not read this CSV: " + str(exc))
