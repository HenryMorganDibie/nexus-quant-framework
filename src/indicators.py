import pandas as pd

def add_indicators(df, rsi_period=14, sma_window=50):
    """Calculates RSI and a Trend Filter based on config settings."""
    delta = df['close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=rsi_period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=rsi_period).mean()
    rs = gain / loss.replace(0, 1e-9) 
    df['rsi'] = 100 - (100 / (1 + rs))
    
    df['sma_filter'] = df['close'].rolling(window=sma_window).mean()
    return df

def generate_signals(df, buy_rsi=30, sell_rsi=70, stop_loss_pct=0.05, take_profit_pct=0.10):
    """Generates signals with Stop Loss and Take Profit logic."""
    df['signal'] = 0
    in_position = False
    entry_price = 0

    for i in range(len(df)):
        current_price = df['close'].iloc[i]
        current_rsi = df['rsi'].iloc[i]
        current_sma = df['sma_filter'].iloc[i]

        if pd.isna(current_sma):
            continue

        # 1. Entry Logic (Buy)
        if not in_position and current_rsi < buy_rsi and current_price > current_sma:
            df.iloc[i, df.columns.get_loc('signal')] = 1
            entry_price = current_price
            in_position = True

        # 2. Exit Logic (Sell)
        elif in_position:
            # Calculate current performance of the trade
            price_change_pct = (current_price - entry_price) / entry_price
            
            # Conditions for exiting
            stop_loss_hit = price_change_pct <= -stop_loss_pct
            take_profit_hit = price_change_pct >= take_profit_pct
            rsi_overbought = current_rsi > sell_rsi

            if stop_loss_hit or take_profit_hit or rsi_overbought:
                df.iloc[i, df.columns.get_loc('signal')] = -1
                in_position = False
                
    return df