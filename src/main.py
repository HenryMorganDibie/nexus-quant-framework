import matplotlib
matplotlib.use('Agg') 
import pandas as pd
import matplotlib.pyplot as plt
import os

# Internal module imports
from downloader import download_portfolio
from indicators import add_indicators, generate_signals
from backtester import compute_strategy_returns, get_performance_metrics
from visualizer import create_combined_dashboard
from scanner import scan_market
from engine import run_quant_logic, load_config  # Integrated unified engine

# Ensure output directory exists
if not os.path.exists("outputs"):
    os.makedirs("outputs")

def run_pipeline(symbol, config):
    print(f"\n--- Starting Pipeline for {symbol} ---")
    file_path = f"data/{symbol.lower()}_daily.csv"
    
    if not os.path.exists(file_path):
        print(f"⚠️ Skipping {symbol}: {file_path} not found.")
        return None

    df = pd.read_csv(file_path, index_col=0, parse_dates=True)
    df = df.sort_index() 

    # 1. Run Strategy Logic from Central Engine
    df = run_quant_logic(df, symbol, config)
    
    # 2. Compute Returns
    df = compute_strategy_returns(df)
    
    # 3. Report Results
    print(f"✅ Analysis complete for {symbol}")
    metrics = get_performance_metrics(df) 
    
    # 4. Save results
    df.to_csv(f"outputs/{symbol}_results.csv")
    
    # 5. Visual Output (Individual Charts)
    plt.figure(figsize=(10, 5))
    plt.plot(df['cum_strategy_returns'], label='Strategy', color='blue')
    plt.plot(df['cum_market_returns'], label='Buy & Hold', color='gray', alpha=0.5)
    plt.title(f"{symbol} Performance (Config-Driven)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig(f"outputs/{symbol}_chart.png")
    plt.close() 

    return metrics 

# --- Main Execution Block ---

if __name__ == "__main__":
    print("🚀 KingHenryMorgan Quant Engine Initializing...")
    
    # Load the master configuration
    config_data = load_config()
    
    if config_data:
        portfolio = config_data.get("portfolio", [])
        
        # STEP 1: DOWNLOADER - Sync data
        print(f"📂 Portfolio Loaded: {portfolio}")
        download_portfolio(portfolio)
        
        summary_results = []
        
        # STEP 2: BACKTESTER - Historical Analysis
        for stock in portfolio:
            res = run_pipeline(stock, config_data)
            if res:
                ret, sharpe, mdd, trades = res
                summary_results.append({
                    "Symbol": stock,
                    "Return": f"{ret:.2%}",
                    "MaxDD": f"{mdd:.2%}",
                    "Sharpe": round(sharpe, 2),
                    "Trades": trades
                })
        
        # Save Leaderboard
        summary_df = pd.DataFrame(summary_results)
        summary_df.to_csv("outputs/portfolio_summary.csv", index=False)
        
        print("\n" + "="*40)
        print("🏆 FINAL PORTFOLIO LEADERBOARD")
        print("="*40)
        print(summary_df.to_string(index=False))
        print("="*40)

        # STEP 3: VISUALIZER - Multi-line Comparison
        print("\n📊 Generating Portfolio Dashboard...")
        create_combined_dashboard()

        # STEP 4: SCANNER - Live Signals for Today
        print("\n🔍 Running live scanner for current opportunities...")
        scan_market(portfolio)

        print("\n✨ All processes complete. System optimized.")
    else:
        print("❌ Engine failed to start: No config loaded.")