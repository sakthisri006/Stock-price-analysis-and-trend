# Stock Price Analysis and Trend

A Python-based financial data analysis and trend detection tool that fetches historical stock market data, computes technical indicators, identifies market trends, and generates visual reports.

## Features
- **Live & Historical Data Fetching:** Supports NSE/BSE tickers (e.g., `TCS.NS`, `RELIANCE.NS`) and US tickers (e.g., `AAPL`, `MSFT`) via Yahoo Finance (`yfinance`).
- **Technical Indicators:**
  - **20-Day & 50-Day Simple Moving Averages (SMA)** for short- and medium-term trend crossovers.
  - **14-Day Relative Strength Index (RSI)** to detect overbought and oversold conditions.
  - **Annualized 20-Day Rolling Volatility** to measure price fluctuation risk.
- **Automated Trend Classification:** Classifies market direction into **Bullish**, **Bearish**, or **Sideways** regimes and estimates a 7-day linear regression trend trajectory.
- **Visual & CSV Reporting:** Exports a high-resolution 3-panel chart (`Price + SMAs`, `Volume`, `RSI`) and a `.csv` dataset.

## Tech Stack
- **Language:** Python 3.9+
- **Libraries:** `yfinance`, `pandas`, `numpy`, `matplotlib`, `scikit-learn`

## Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/stock-price-analysis-trend.git](https://github.com/YOUR_USERNAME/stock-price-analysis-trend.git)
   cd stock-price-analysis-trend
