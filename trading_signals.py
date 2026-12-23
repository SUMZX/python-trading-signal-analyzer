# Simple Moving Average Trading Signal Analyzer
# Educational example using sample prices

prices = [100, 102, 101, 104, 106, 108, 107, 110, 112, 115]

short_average = sum(prices[-3:]) / 3
long_average = sum(prices[-5:]) / 5

print("Latest Price:", prices[-1])
print("3-Day Average:", round(short_average, 2))
print("5-Day Average:", round(long_average, 2))

if short_average > long_average:
    print("Signal: BUY BIAS")
    print("Reason: Short-term prices are stronger.")
elif short_average < long_average:
    print("Signal: SELL BIAS")
    print("Reason: Short-term prices are weaker.")
else:
    print("Signal: NEUTRAL")
