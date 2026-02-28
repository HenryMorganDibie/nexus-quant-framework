# 📈 Nexus Quantitative Framework

A modular, end-to-end quantitative trading framework built in Python. This system automates the entire research and execution lifecycle: from high-fidelity data ingestion and historical backtesting to live market scanning and performance visualization.

## 🚀 Key Features

* **Automated Data Pipeline:** Synchronizes local CSV data with real-time market action using the `yfinance` API.
* **Vectorized Backtesting:** High-performance calculation of historical returns using Pandas, handling thousands of data points in milliseconds.
* **Risk-Adjusted Metrics:** Reports professional-grade statistics including **Sharpe Ratio** and **Maximum Drawdown**.
* **Config-Driven Architecture:** A centralized `config.json` allows for global strategy defaults with ticker-specific overrides (e.g., custom RSI levels for volatile assets like TSLA).
* **Live Market Scanner:** A real-time terminal dashboard that applies the exact backtested logic to current market prices to generate actionable "Buy/Sell/Wait" signals.
* **Visual Analytics:** Generates individual equity curves and a multi-asset "Portfolio Leaderboard" dashboard.

---

## 🏗️ Project Structure

```text
MyQuantProject/
├── config.json            # Central Command: Tickers & Strategy Parameters
├── data/                  # Local storage for historical OHLCV data
├── outputs/               # Strategy results, CSV logs, and PNG charts
└── src/
    ├── main.py            # The Orchestrator (Run this to start the engine)
    ├── engine.py          # Unified Logic Brain (Shared by Backtester & Scanner)
    ├── downloader.py      # Data Ingestion Utility
    ├── indicators.py      # Technical Analysis (RSI, SMA, Signal Logic)
    ├── backtester.py      # Performance & Risk Accounting
    ├── visualizer.py      # Portfolio Equity Curve Aggregator
    └── scanner.py         # Live Market Radar

```

---

## 🛠️ Installation & Setup

### 1. Clone & Environment

```bash
git clone https://github.com/yourusername/KingHenryMorgan-Quant-Engine.git
cd KingHenryMorgan-Quant-Engine
python -m venv .venv
source .venv/bin/activate  # Or `.venv\Scripts\activate` on Windows

```

### 2. Install Dependencies

```bash
pip install -r requirements.txt

```

---

## 🚦 How to Use

### 1. Configure your Portfolio

Open `config.json` to define which stocks you want to analyze and set your risk parameters:

```json
{
  "portfolio": ["AAPL", "TSLA", "NVDA"],
  "defaults": {
    "rsi_period": 14,
    "sma_window": 50,
    "stop_loss_pct": 0.05
  }
}

```

### 2. Run the Full Suite

Execute the main orchestrator to download data, run backtests, generate charts, and scan the live market:

```bash
python src/main.py

```

---

## 📊 Sample Output: The Leaderboard

When the engine completes, it produces a high-level performance summary:

| Symbol | Return | MaxDD | Sharpe | Trades |
| --- | --- | --- | --- | --- |
| **TSLA** | **13.20%** | **0.00%** | **0.76** | 2 |
| **AAPL** | 7.86% | -1.36% | 0.54 | 3 |
| **MSFT** | -5.80% | -7.24% | -0.61 | 6 |

---

## 🛡️ Strategy Logic

The current core strategy utilizes a **Mean Reversion** approach:

1. **Trend Filter:** Price must be above the **50-day SMA** (to ensure we aren't "catching a falling knife").
2. **Entry:** Triggered when the **14-day RSI** crosses below 30 (Oversold).
3. **Exit:** Triggered by a **10% Take Profit**, a **5% Stop Loss**, or the RSI crossing above 70 (Overbought).

---

## 📝 Future Roadmap

* [ ] Implement **Walk-Forward Optimization** to reduce curve fitting.
* [ ] Add **Transaction Fee** modeling (0.1% per trade).
* [ ] Integrate **Telegram/Discord Alerts** for live scanner signals.

---

### 💼 Technical Expertise Demonstrated

* **Software Design:** Decoupling logic to solve circular dependencies.
* **Finance:** Risk management via Drawdown and Sharpe Ratio analysis.
* **Data Science:** Vectorized data manipulation with Pandas and NumPy.