import yfinance as yf
import os
import psycopg2
from datetime import datetime

DB_USER = os.getenv("POSTGRES_USER")
DB_PASS = os.getenv("POSTGRES_PASSWORD")
DB_NAME = os.getenv("POSTGRES_DB")
DB_HOST = "postgres"

def fetch_stock(symbol):
    try:
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period="1d")
        if hist.empty:
            print(f"No data for {symbol}")
            return None
        row = hist.iloc[-1]
        return {
            "date": row.name.to_pydatetime(),
            "open": row["Open"],
            "high": row["High"],
            "low": row["Low"],
            "close": row["Close"],
            "volume": row["Volume"]
        }
    except Exception as e:
        print(f"Error fetching {symbol}: {e}")
        return None

def update_database(symbol, data):
    if not data:
        return
    try:
        conn = psycopg2.connect(
            dbname=DB_NAME, user=DB_USER, password=DB_PASS, host=DB_HOST
        )
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO stock_prices(symbol, date, open, high, low, close, volume)
            VALUES (%s,%s,%s,%s,%s,%s,%s)
            ON CONFLICT (symbol, date) DO UPDATE
            SET open=EXCLUDED.open,
                high=EXCLUDED.high,
                low=EXCLUDED.low,
                close=EXCLUDED.close,
                volume=EXCLUDED.volume;
        """, (
            symbol,
            data["date"],
            data["open"],
            data["high"],
            data["low"],
            data["close"],
            data["volume"]
        ))
        conn.commit()
        cur.close()
        conn.close()
        print(f"Database updated for {symbol}")
    except Exception as e:
        print(f"Error updating database: {e}")

if __name__ == "__main__":
    stock_list = ["AAPL", "MSFT", "GOOG"]
    for stock in stock_list:
        data = fetch_stock(stock)
        update_database(stock, data)
