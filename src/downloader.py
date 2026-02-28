import yfinance as yf
import os
import pandas as pd

def download_portfolio(tickers):
    """Downloads 5 years of daily data for a list of stocks."""
    if not os.path.exists("data"):
        os.makedirs("data")
        
    for symbol in tickers:
        print(f"📡 Fetching data for {symbol}...")
        try:
            # Download 5 years of data
            df = yf.download(symbol, period="5y", interval="1d", auto_adjust=True)
            
            if df.empty:
                print(f"⚠️ Skipping {symbol}: No data found.")
                continue

            # Flatten Multi-Index columns if present (yfinance v0.2.x+ behavior)
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)

            # Standardize column names (close, open, high, low, volume)
            df.columns = [col.lower().replace(' ', '_') for col in df.columns]
            
            # Save to the data folder
            file_path = f"data/{symbol.lower()}_daily.csv"
            df.to_csv(file_path)
            print(f"✅ Success: Saved {len(df)} rows to {file_path}")
            
        except Exception as e:
            print(f"❌ Failed to download {symbol}: {e}")

if __name__ == "__main__":
    # This allows the script to still run independently for testing
    test_stocks = ["AAPL", "NVDA", "TSLA"]
    download_portfolio(test_stocks)