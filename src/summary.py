import pandas as pd
import os

def generate_leaderboard():
    results = []
    output_dir = "outputs"
    
    if not os.path.exists(output_dir):
        print("No outputs found.")
        return

    files = [f for f in os.listdir(output_dir) if f.endswith("_results.csv")]
    
    for file in files:
        symbol = file.split('_')[0].upper()
        df = pd.read_csv(os.path.join(output_dir, file))
        
        final_return = (df['cum_strategy_returns'].iloc[-1] - 1) * 100
        daily_rets = df['strategy_returns'].dropna()
        sharpe = (daily_rets.mean() / daily_rets.std()) * (252**0.5) if daily_rets.std() != 0 else 0
            
        results.append({
            "Ticker": symbol,
            "Return %": round(final_return, 2),
            "Sharpe": round(sharpe, 2)
        })

    summary_df = pd.DataFrame(results)
    if not summary_df.empty:
        summary_df = summary_df.sort_values(by="Sharpe", ascending=False)
        print("\n" + "="*45)
        print("        LIVE PORTFOLIO LEADERBOARD")
        print("="*45)
        print(summary_df.to_string(index=False))
        print("="*45)
    else:
        print("No results found.")

if __name__ == "__main__":
    generate_leaderboard()