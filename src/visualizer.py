import matplotlib
matplotlib.use('Agg')  # Prevents the Tkinter/Tcl error by not opening a window
import pandas as pd
import matplotlib.pyplot as plt
import os

# Set style
plt.style.use('seaborn-v0_8-darkgrid')

def create_combined_dashboard():
    output_dir = "outputs"
    # Filter for results files
    files = [f for f in os.listdir(output_dir) if f.endswith("_results.csv")]
    
    if not files:
        print("❌ No result files found in /outputs.")
        return

    plt.figure(figsize=(12, 7))
    
    for file in files:
        symbol = file.split("_")[0]
        # Read the file and ensure the date is the index
        df = pd.read_csv(os.path.join(output_dir, file), index_col=0, parse_dates=True)
        
        # Plotting the cumulative strategy returns
        plt.plot(df.index, df['cum_strategy_returns'], label=f"{symbol} Strategy", linewidth=1.5)

    plt.axhline(y=1.0, color='black', linestyle='--', alpha=0.5)
    plt.title("Portfolio Equity Curves: KingHenryMorgan Strategy Comparison", fontsize=14)
    plt.xlabel("Date")
    plt.ylabel("Cumulative Growth (Base 1.0)")
    plt.legend(loc='upper left')
    plt.grid(True, alpha=0.3)
    
    combined_path = os.path.join(output_dir, "portfolio_comparison.png")
    plt.savefig(combined_path)
    plt.close() # Clean up memory
    print(f"📈 Dashboard successfully saved to: {combined_path}")

if __name__ == "__main__":
    print("📊 Generating Portfolio Dashboard...")
    create_combined_dashboard()