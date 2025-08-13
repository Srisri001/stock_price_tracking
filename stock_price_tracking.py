import yfinance as yf
import time

# ===== CONFIGURATION =====
STOCK_SYMBOL = "META"    # Example: Apple Inc.
TARGET_PRICE = 200.00    # Alert when price >= target
REFRESH_INTERVAL = 10    # Seconds between checks

def track_stock():
    while True:
        try:
            stock = yf.Ticker(STOCK_SYMBOL)
            price = stock.history(period="1d")["Close"].iloc[-1]  # Latest closing price
            print(f"Current price of {STOCK_SYMBOL}: ${price:.2f}")

            if price >= TARGET_PRICE:
                print(f"🚨 ALERT: {STOCK_SYMBOL} has reached your target price of ${TARGET_PRICE}")
            
            time.sleep(REFRESH_INTERVAL)
            print("-" * 40)  # Separator for readability

        except Exception as e:
            print(f"⚠ Error fetching stock data: {e}")
            time.sleep(REFRESH_INTERVAL)

if __name__ == "__main__":
    track_stock()
