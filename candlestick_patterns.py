import pandas as pd

# Sample candle data for learning
data = {
    "Open": [100, 105, 103, 108, 106],
    "High": [106, 107, 110, 111, 113],
    "Low": [99, 101, 102, 104, 105],
    "Close": [105, 103, 109, 106, 112]
}

df = pd.DataFrame(data)


def detect_patterns(df):
    for i in range(len(df)):
        candle = df.iloc[i]

        body = abs(candle["Close"] - candle["Open"])
        candle_range = candle["High"] - candle["Low"]

        if candle_range == 0:
            continue

        body_ratio = body / candle_range

        print(f"\nCandle {i + 1}")

        if body_ratio < 0.1:
            print("Pattern: Doji")
            print("Meaning: Buyers and sellers are balanced.")

        elif candle["Close"] > candle["Open"]:
            print("Pattern: Bullish Candle")
            print("Meaning: Buyers pushed the price higher.")

        else:
            print("Pattern: Bearish Candle")
            print("Meaning: Sellers pushed the price lower.")


detect_patterns(df)
