import json
import os
from indicators import add_indicators, generate_signals

def load_config():
    config_path = "config.json"
    if not os.path.exists(config_path):
        return None
    with open(config_path, "r") as f:
        return json.load(f)

def get_ticker_settings(symbol, config):
    settings = config["defaults"].copy()
    if symbol in config.get("overrides", {}):
        settings.update(config["overrides"][symbol])
    return settings

def run_quant_logic(df, symbol, config):
    s = get_ticker_settings(symbol, config)
    df = add_indicators(df, rsi_period=s["rsi_period"], sma_window=s["sma_window"]) 
    df = generate_signals(
        df, 
        buy_rsi=s["rsi_buy_level"], 
        sell_rsi=s["rsi_sell_level"], 
        stop_loss_pct=s["stop_loss_pct"],
        take_profit_pct=s.get("take_profit_pct", 0.10)
    )
    return df