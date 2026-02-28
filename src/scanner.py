import yfinance as yf
import pandas as pd
import os
from engine import run_quant_logic, load_config

def scan_market(tickers):
    # Load config to get custom RSI/SMA settings for each ticker
    config = load_config()
    if not config:
        print("❌ Error: Could not load config for scanner.")
        return

    print(f"\n--- LIVE MARKET SCANNER ({pd.Timestamp.now().strftime('%Y-%m-%d %H:%M')}) ---")
    print(f"{'TICKER':<8} | {'PRICE':<10} | {'RSI':<6} | {'SMA_FILTER':<10} | {'ACTION'}")
    print("-" * 75)

    for symbol in tickers:
        try:
            # 1. Fetch live data (100 days is plenty for a 50-day SMA + 14-day RSI)
            df = yf.download(symbol, period="100d", interval="1d", progress=False, auto_adjust=True)
            
            if df.empty:
                print(f"Skipping {symbol}: No data found.")
                continue

            # Flatten Multi-Index columns and standardize
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
            df.columns = [col.lower().replace(' ', '_') for col in df.columns]

            # 2. RUN UNIFIED LOGIC 
            # We now pass symbol and config to ensure it uses your specific overrides
            df = run_quant_logic(df, symbol, config)

            # 3. Analyze the Latest Market State (Last Row)
            latest = df.iloc[-1]
            price = round(latest['close'], 2)
            rsi = round(latest['rsi'], 2)
            sma = round(latest['sma_filter'], 2)
            
            # Action Logic based on the Engine's signal
            action = "WAIT (Neutral)"
            
            if latest['signal'] == 1:
                action = "★★★ BUY SIGNAL ★★★"
            elif latest['rsi'] > 70:
                action = "EXIT/SELL (Overbought)"
            elif latest['close'] < latest['sma_filter']:
                action = "WAIT (Bearish Trend)"

            print(f"{symbol:<8} | ${price:<9} | {rsi:<6} | {sma:<10} | {action}")
            
        except Exception as e:
            print(f"❌ Error scanning {symbol}: {e}")

if __name__ == "__main__":
    # Fallback list if run as a standalone script
    portfolio = ["AAPL", "NVDA", "TSLA", "MSFT", "AMD"]
    scan_market(portfolio)