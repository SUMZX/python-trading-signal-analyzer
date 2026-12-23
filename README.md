# Python Trading Signal Analyzer

A beginner-friendly dashboard for exploring historical stock or commodity prices. Supports NSE/MCX **CSV data you provide**; no live feed is included.

## What it does
- Candlestick chart and 5/10-period moving averages
- RSI (14), MACD (12, 26, 9)
- Plain-English upward/downward/mixed bias explanation
- Basic doji-like/bullish/bearish candle labels
- CSV checks for missing or invalid prices

## Start locally
1. Install Python 3.10 or newer.
2. Download the project files to one folder.
3. Open a terminal in that folder.
4. Run `python -m pip install -r requirements.txt`
5. Run `python -m streamlit run app.py`
6. In the browser, upload `sample_prices.csv` to try it.

## CSV format
Columns: `Date,Open,High,Low,Close` and optional `Volume`. Dates must be readable, such as `2026-01-01`. Each row represents one time period. Use at least 35 rows.

## Important
Sample prices are **synthetic**, not real market history. This tool is educational, does not connect to a broker, and does not place orders. Signals do not establish profitability. Test carefully before any real-world use.

## Credits
This implementation was prepared with Microsoft Copilot. It uses the open-source Streamlit, pandas, NumPy, and Plotly packages. Do not claim other people's code as your own.
