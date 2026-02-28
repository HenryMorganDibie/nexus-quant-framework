import pandas as pd
import numpy as np

def compute_strategy_returns(df):
    """
    Calculates returns based on signals. 
    """
    # 1. Calculate daily market returns
    df['market_returns'] = df['close'].pct_change().fillna(0)
    
    # 2. Shift signals by 1 to trade at the next day's price (Avoids Look-ahead Bias)
    df['strategy_returns'] = df['market_returns'] * df['signal'].shift(1).fillna(0)
    
    # 3. Calculate cumulative growth (Starting at 1.0)
    df['cum_market_returns'] = (1 + df['market_returns']).cumprod()
    df['cum_strategy_returns'] = (1 + df['strategy_returns']).cumprod()
    
    # 4. Handle zeros or NaNs to prevent the -100% wipeout bug
    df['cum_strategy_returns'] = df['cum_strategy_returns'].replace(0, np.nan).ffill().fillna(1.0)
    
    return df

def get_performance_metrics(df):
    # 1. Total Return
    final_value = df['cum_strategy_returns'].iloc[-1]
    total_return = final_value - 1
    
    # 2. Sharpe Ratio (Risk-Adjusted Return)
    daily_rets = df['strategy_returns'].dropna()
    if daily_rets.std() != 0:
        sharpe = (daily_rets.mean() / daily_rets.std()) * (252**0.5)
    else:
        sharpe = 0
    
    # 3. Maximum Drawdown (The Pain Metric)
    rolling_max = df['cum_strategy_returns'].cummax()
    drawdown = (df['cum_strategy_returns'] / rolling_max) - 1
    max_drawdown = drawdown.min()
    
    # 4. Trade Count
    num_trades = len(df[df['signal'] == 1])
        
    print(f"Total Strategy Return: {total_return:.2%}")
    print(f"Max Drawdown: {max_drawdown:.2%}")
    print(f"Sharpe Ratio: {sharpe:.2f}")
    print(f"Total Trades Executed: {num_trades}")
    
    return total_return, sharpe, max_drawdown, num_trades