import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression


def fetch_stock_data(ticker: str, period: str = "1y") -> pd.DataFrame:
    """Download historical stock data from Yahoo Finance."""
    print(f"\nFetching {period} historical data for {ticker}...")
    df = yf.download(ticker, period=period, auto_adjust=True, progress=False)

    if df.empty:
        raise ValueError(f"No data found for ticker '{ticker}'. Check the symbol (e.g., TCS.NS, RELIANCE.NS, AAPL).")

    # Flatten MultiIndex columns if returned by newer yfinance versions
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    return df


def add_technical_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate Moving Averages, Daily Returns, Volatility, and RSI."""
    data = df.copy()

    # Simple Moving Averages (20-day short-term, 50-day medium-term)
    data["SMA_20"] = data["Close"].rolling(window=20).mean()
    data["SMA_50"] = data["Close"].rolling(window=50).mean()

    # Daily percentage return & 20-day rolling volatility
    data["Daily_Return"] = data["Close"].pct_change()
    data["Volatility_20D"] = data["Daily_Return"].rolling(window=20).std() * np.sqrt(252)

    # Relative Strength Index (14-day RSI)
    delta = data["Close"].diff()
    gain = delta.clip(lower=0).rolling(window=14).mean()
    loss = (-delta.clip(upper=0)).rolling(window=14).mean()
    rs = gain / loss
    data["RSI_14"] = 100 - (100 / (1 + rs))

    return data


def analyze_trend(data: pd.DataFrame, ticker: str) -> dict:
    """Identify current trend signals and run a 7-day linear trend projection."""
    latest = data.iloc[-1]
    start_price = data["Close"].iloc[0]
    current_price = latest["Close"]
    total_return_pct = ((current_price - start_price) / start_price) * 100

    # Trend classification using SMA crossover
    if latest["SMA_20"] > latest["SMA_50"] and current_price > latest["SMA_20"]:
        trend_signal = "BULLISH (Uptrend)"
    elif latest["SMA_20"] < latest["SMA_50"] and current_price < latest["SMA_20"]:
        trend_signal = "BEARISH (Downtrend)"
    else:
        trend_signal = "SIDEWAYS / CONSOLIDATION"

    # RSI interpretation
    rsi = latest["RSI_14"]
    if rsi >= 70:
        rsi_status = "Overbought (>= 70)"
    elif rsi <= 30:
        rsi_status = "Oversold (<= 30)"
    else:
        rsi_status = "Neutral (30 - 70)"

    # Short-term Linear Regression trend projection (last 30 trading days -> next 7 days)
    recent = data.tail(30).reset_index()
    X = np.arange(len(recent)).reshape(-1, 1)
    y = recent["Close"].values
    model = LinearRegression().fit(X, y)

    future_days = np.arange(len(recent), len(recent) + 7).reshape(-1, 1)
    predicted_7d_price = float(model.predict(future_days)[-1])

    summary = {
        "Ticker": ticker,
        "Current Price": round(float(current_price), 2),
        "Period High": round(float(data["High"].max()), 2),
        "Period Low": round(float(data["Low"].min()), 2),
        "Period Return (%)": round(float(total_return_pct), 2),
        "20-Day SMA": round(float(latest["SMA_20"]), 2),
        "50-Day SMA": round(float(latest["SMA_50"]), 2),
        "14-Day RSI": round(float(rsi), 2),
        "RSI Status": rsi_status,
        "Overall Trend": trend_signal,
        "7-Day Linear Trend Target": round(predicted_7d_price, 2),
    }
    return summary


def plot_analysis(data: pd.DataFrame, ticker: str, output_file: str = "stock_trend_report.png"):
    """Generate and save a 3-panel chart: Price & SMAs, Volume, and RSI."""
    fig, (ax1, ax2, ax3) = plt.subplots(
        3, 1, figsize=(12, 9), sharex=True, gridspec_kw={"height_ratios": [3, 1, 1]}
    )
    plt.style.use("seaborn-v0_8-whitegrid")

    # Panel 1: Closing Price & Moving Averages
    ax1.plot(data.index, data["Close"], label="Close Price", color="#1f77b4", linewidth=1.8)
    ax1.plot(data.index, data["SMA_20"], label="20-Day SMA", color="#ff7f0e", linestyle="--", linewidth=1.4)
    ax1.plot(data.index, data["SMA_50"], label="50-Day SMA", color="#2ca02c", linestyle="-.", linewidth=1.4)
    ax1.set_title(f"{ticker} - Stock Price Analysis & Trend", fontsize=14, fontweight="bold")
    ax1.set_ylabel("Price")
    ax1.legend(loc="upper left")

    # Panel 2: Trading Volume
    ax2.bar(data.index, data["Volume"], color="#7f7f7f", alpha=0.6)
    ax2.set_ylabel("Volume")

    # Panel 3: 14-Day RSI
    ax3.plot(data.index, data["RSI_14"], label="RSI (14)", color="#9467bd", linewidth=1.5)
    ax3.axhline(70, color="red", linestyle="--", linewidth=1, label="Overbought (70)")
    ax3.axhline(30, color="green", linestyle="--", linewidth=1, label="Oversold (30)")
    ax3.set_ylabel("RSI")
    ax3.set_xlabel("Date")
    ax3.set_ylim(0, 100)
    ax3.legend(loc="upper left", fontsize=8)

    plt.tight_layout()
    plt.savefig(output_file, dpi=300)
    print(f"\nChart saved successfully as '{output_file}'")
    plt.show()


if __name__ == "__main__":
    print("=== Stock Price Analysis & Trend Detector ===")
    user_ticker = input("Enter Stock Ticker (e.g., TCS.NS, RELIANCE.NS, AAPL) [default: TCS.NS]: ").strip().upper()
    if not user_ticker:
        user_ticker = "TCS.NS"

    user_period = input("Enter Time Period (3mo, 6mo, 1y, 2y, 5y) [default: 1y]: ").strip().lower()
    if not user_period:
        user_period = "1y"

    try:
        raw_df = fetch_stock_data(user_ticker, user_period)
        enriched_df = add_technical_indicators(raw_df)
        report = analyze_trend(enriched_df, user_ticker)

        print("\n--- Trend & Technical Summary ---")
        for key, value in report.items():
            print(f"{key:<26}: {value}")

        # Export processed dataset to CSV for reference
        enriched_df.to_csv(f"{user_ticker}_analysis.csv")
        print(f"Processed data saved to '{user_ticker}_analysis.csv'")

        plot_analysis(enriched_df, user_ticker, f"{user_ticker}_trend_report.png")

    except Exception as err:
        print(f"Error: {err}")
