import numpy as np
import pandas as pd

def calculate_indicators(df):
    df = df.copy()
    close = df["Close"]
    df["SMA5"] = close.rolling(5).mean()
    df["SMA10"] = close.rolling(10).mean()
    delta = close.diff()
    gain = delta.clip(lower=0)
    loss = (-delta).clip(lower=0)
    # Wilder-style smoothing after the first 14 observations.
    avg_gain = gain.ewm(alpha=1/14, adjust=False, min_periods=14).mean()
    avg_loss = loss.ewm(alpha=1/14, adjust=False, min_periods=14).mean()
    rs = avg_gain / avg_loss.replace(0, np.nan)
    rsi = 100 - 100 / (1 + rs)
    rsi = rsi.mask((avg_loss == 0) & (avg_gain > 0), 100)
    rsi = rsi.mask((avg_loss == 0) & (avg_gain == 0), 50)
    df["RSI"] = rsi
    df["MACD"] = close.ewm(span=12, adjust=False).mean() - close.ewm(span=26, adjust=False).mean()
    df["MACD_Signal"] = df["MACD"].ewm(span=9, adjust=False).mean()
    return df

def explain_signal(row):
    keys = ["SMA5", "SMA10", "MACD", "MACD_Signal"]
    if any(pd.isna(row[k]) for k in keys):
        return "INSUFFICIENT DATA", "Not enough prices to calculate indicators."
    if row["SMA5"] > row["SMA10"] and row["MACD"] > row["MACD_Signal"]:
        return "UPWARD BIAS", "Both moving averages and MACD suggest upward momentum. This is not a prediction."
    if row["SMA5"] < row["SMA10"] and row["MACD"] < row["MACD_Signal"]:
        return "DOWNWARD BIAS", "Both moving averages and MACD suggest downward momentum. This is not a prediction."
    return "MIXED", "Moving averages and MACD do not agree; there is no clear directional bias."

def candle_label(row):
    span = row["High"] - row["Low"]
    if span <= 0:
        return "No price range"
    if abs(row["Close"] - row["Open"]) / span <= 0.1:
        return "Doji-like: opening and closing prices are close."
    return "Bullish candle: close above open." if row["Close"] > row["Open"] else "Bearish candle: close below open."
