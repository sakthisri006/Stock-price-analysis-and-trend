# Stock Price Analysis and Trend
**Intern ID:** CIS996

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
   git clone [https://github.com/sakthisri006/Stock-price-analysis-and-trend](https://github.com/sakthisri006/Stock-price-analysis-and-trend)
   cd stock-price-analysis-trend
''' ## Sample Output
=== Stock Price Analysis & Trend Detector ===
Enter Stock Ticker (e.g., TCS.NS, RELIANCE.NS, AAPL) [default: TCS.NS]: TCS.NS
Enter Time Period (3mo, 6mo, 1y, 2y, 5y) [default: 1y]: 1y

Fetching 1y historical data for TCS.NS...

--- Trend & Technical Summary ---
Ticker                    : TCS.NS
Current Price             : 4185.40
Period High               : 4492.00
Period Low                : 3710.25
Period Return (%)         : 11.42
20-Day SMA                : 4148.65
50-Day SMA                : 4092.10
14-Day RSI                : 61.34
RSI Status                : Neutral (30 - 70)
Overall Trend             : BULLISH (Uptrend)
7-Day Linear Trend Target : 4219.80
Processed data saved to 'TCS.NS_analysis.csv'

Chart saved successfully as 'TCS.NS_trend_report.png' '''
