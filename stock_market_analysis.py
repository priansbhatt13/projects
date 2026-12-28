"""
Stock Market Analysis
---------------------
A menu-driven project for exploring historical stock prices, calculating
technical indicators, and visualizing price, moving averages, and volume.

Required libraries:
    pip install yfinance pandas numpy matplotlib seaborn

Run:
    python stock_market_analysis.py

Notes:
- Internet access is required for downloading data with yfinance.
- If downloading is unavailable, choose the CSV-loading option.
- This is an educational analysis tool, not investment advice.
"""

from pathlib import Path
import warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

warnings.filterwarnings("ignore", category=FutureWarning)

DATA_DIR = Path("data")
OUTPUT_DIR = Path("output")
DATA_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")


def download_stock_data():
    """Download historical stock data from Yahoo Finance."""
    try:
        import yfinance as yf
    except ImportError:
        print("\nyfinance is not installed. Install it using: pip install yfinance")
        return None

    ticker = input("Enter stock ticker (example: AAPL, MSFT, RELIANCE.NS): ").strip().upper()
    if not ticker:
        print("Ticker cannot be empty.")
        return None

    period = input("Enter period (1mo, 3mo, 6mo, 1y, 2y, 5y, max) [1y]: ").strip() or "1y"
    interval = input("Enter interval (1d, 1wk, 1mo) [1d]: ").strip() or "1d"

    try:
        data = yf.download(
            ticker,
            period=period,
            interval=interval,
            auto_adjust=True,
            progress=False,
        )
        if data.empty:
            print("No data returned. Check the ticker, period, and internet connection.")
            return None

        # yfinance may return MultiIndex columns for a single ticker.
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.get_level_values(0)

        data.index.name = "Date"
        data = data.reset_index()
        data["Ticker"] = ticker
        safe_ticker = ticker.replace("/", "_")
        file_path = DATA_DIR / f"{safe_ticker}_stock_data.csv"
        data.to_csv(file_path, index=False)

        print(f"\nDownloaded {len(data)} rows for {ticker}.")
        print(f"Saved data to: {file_path}")
        return prepare_data(data)
    except Exception as exc:
        print(f"Download failed: {exc}")
        return None


def load_csv_data():
    """Load stock data from a user-provided CSV file."""
    file_name = input("Enter CSV file path [data/stock_data.csv]: ").strip()
    if not file_name:
        file_name = "data/stock_data.csv"

    path = Path(file_name)
    if not path.exists():
        print(f"File not found: {path}")
        print("Download data first, or provide the path to an existing CSV file.")
        return None

    try:
        data = pd.read_csv(path)
        return prepare_data(data)
    except Exception as exc:
        print(f"Could not load CSV: {exc}")
        return None


def prepare_data(data):
    """Standardize columns and validate the minimum required price fields."""
    data = data.copy()
    data.columns = [str(col).strip().title() for col in data.columns]

    # Accept common date-column spellings.
    date_col = next((c for c in data.columns if c.lower() in ("date", "datetime", "timestamp")), None)
    if date_col is None:
        print("CSV must contain a Date column.")
        return None

    data[date_col] = pd.to_datetime(data[date_col], errors="coerce")
    data = data.dropna(subset=[date_col]).rename(columns={date_col: "Date"})
    data = data.sort_values("Date").drop_duplicates(subset=["Date"]).set_index("Date")

    # Normalize common price-column names.
    aliases = {
        "Adj Close": "Close",
        "Adjclose": "Close",
        "Closing Price": "Close",
        "Open Price": "Open",
        "High Price": "High",
        "Low Price": "Low",
        "Trading Volume": "Volume",
    }
    data = data.rename(columns={k: v for k, v in aliases.items() if k in data.columns})

    required = ["Close"]
    missing = [col for col in required if col not in data.columns]
    if missing:
        print(f"Missing required column(s): {', '.join(missing)}. A Close column is required.")
        return None

    for col in ["Open", "High", "Low", "Close", "Volume"]:
        if col in data.columns:
            data[col] = pd.to_numeric(data[col], errors="coerce")

    data = data.dropna(subset=["Close"])
    if data.empty:
        print("No valid closing-price records were found.")
        return None

    if "Volume" not in data.columns:
        data["Volume"] = np.nan

    return data


def calculate_indicators(data):
    """Add moving averages, daily returns, and rolling volatility."""
    result = data.copy()
    result["SMA_20"] = result["Close"].rolling(window=20, min_periods=1).mean()
    result["SMA_50"] = result["Close"].rolling(window=50, min_periods=1).mean()
    result["Daily_Return_%"] = result["Close"].pct_change() * 100
    result["Volatility_20"] = result["Daily_Return_%"].rolling(window=20).std()
    result["Cumulative_Return_%"] = (
        (result["Close"] / result["Close"].iloc[0]) - 1
    ) * 100
    return result


def show_summary(data):
    """Display key descriptive statistics and period performance."""
    close = data["Close"].dropna()
    if close.empty:
        print("No closing-price data available.")
        return

    first_price = close.iloc[0]
    last_price = close.iloc[-1]
    total_return = ((last_price / first_price) - 1) * 100

    print("\n========== STOCK SUMMARY ==========")
    print(f"Start date:       {close.index.min().date()}")
    print(f"End date:         {close.index.max().date()}")
    print(f"Trading records:  {len(close)}")
    print(f"First close:      {first_price:,.2f}")
    print(f"Latest close:     {last_price:,.2f}")
    print(f"Highest close:    {close.max():,.2f}")
    print(f"Lowest close:     {close.min():,.2f}")
    print(f"Average close:    {close.mean():,.2f}")
    print(f"Median close:     {close.median():,.2f}")
    print(f"Period return:    {total_return:.2f}%")

    if data["Volume"].notna().any():
        print(f"Average volume:   {data['Volume'].mean():,.0f}")
    print("\nDescriptive statistics:")
    print(data[["Close", "Volume"]].describe().round(2))


def plot_price_and_moving_averages(data):
    """Plot closing price with 20-day and 50-day simple moving averages."""
    indicators = calculate_indicators(data)
    plt.figure(figsize=(12, 6))
    plt.plot(indicators.index, indicators["Close"], label="Closing Price", linewidth=1.8)
    plt.plot(indicators.index, indicators["SMA_20"], label="20-day SMA", linewidth=1.4)
    plt.plot(indicators.index, indicators["SMA_50"], label="50-day SMA", linewidth=1.4)
    plt.title("Stock Price and Moving Averages")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "price_moving_averages.png", dpi=150)
    plt.show()


def plot_trading_volume(data):
    """Plot daily trading volume when volume data is available."""
    if data["Volume"].isna().all():
        print("Volume data is not available in this dataset.")
        return

    plt.figure(figsize=(12, 5))
    plt.bar(data.index, data["Volume"], width=1.0)
    plt.title("Trading Volume Over Time")
    plt.xlabel("Date")
    plt.ylabel("Volume")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "trading_volume.png", dpi=150)
    plt.show()


def plot_daily_returns(data):
    """Plot daily percentage returns."""
    returns = data["Close"].pct_change().dropna() * 100
    if returns.empty:
        print("Not enough data to calculate daily returns.")
        return

    plt.figure(figsize=(12, 5))
    plt.plot(returns.index, returns, linewidth=0.8, label="Daily return")
    plt.axhline(0, linewidth=1)
    plt.title("Daily Stock Returns")
    plt.xlabel("Date")
    plt.ylabel("Return (%)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "daily_returns.png", dpi=150)
    plt.show()


def plot_dashboard(data):
    """Display a dashboard of price, moving averages, volume, and returns."""
    indicators = calculate_indicators(data)
    fig, axes = plt.subplots(3, 1, figsize=(13, 11), sharex=True)

    axes[0].plot(indicators.index, indicators["Close"], label="Close")
    axes[0].plot(indicators.index, indicators["SMA_20"], label="SMA 20")
    axes[0].plot(indicators.index, indicators["SMA_50"], label="SMA 50")
    axes[0].set_title("Price and Moving Averages")
    axes[0].set_ylabel("Price")
    axes[0].legend()

    if indicators["Volume"].notna().any():
        axes[1].bar(indicators.index, indicators["Volume"])
        axes[1].set_ylabel("Volume")
        axes[1].set_title("Trading Volume")
    else:
        axes[1].text(0.5, 0.5, "Volume data unavailable", ha="center", va="center")
        axes[1].set_title("Trading Volume")

    axes[2].plot(indicators.index, indicators["Daily_Return_%"], linewidth=0.8)
    axes[2].axhline(0, linewidth=1)
    axes[2].set_title("Daily Returns")
    axes[2].set_ylabel("Return (%)")
    axes[2].set_xlabel("Date")

    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "stock_dashboard.png", dpi=150)
    plt.show()


def plot_correlation_heatmap(data):
    """Plot correlations among available numeric columns."""
    numeric = data.select_dtypes(include=[np.number])
    if numeric.shape[1] < 2:
        print("At least two numeric columns are required for a correlation heatmap.")
        return

    plt.figure(figsize=(9, 6))
    sns.heatmap(numeric.corr(), annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
    plt.title("Stock Data Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "correlation_heatmap.png", dpi=150)
    plt.show()


def show_trend(data):
    """Provide a simple trend description using the latest moving averages."""
    indicators = calculate_indicators(data)
    latest = indicators.iloc[-1]

    print("\n========== TREND ANALYSIS ==========")
    print(f"Latest closing price: {latest['Close']:,.2f}")
    print(f"20-day SMA:           {latest['SMA_20']:,.2f}")
    print(f"50-day SMA:           {latest['SMA_50']:,.2f}")

    if latest["SMA_20"] > latest["SMA_50"]:
        print("Observation: The 20-day SMA is above the 50-day SMA.")
        print("This can indicate stronger recent price momentum.")
    elif latest["SMA_20"] < latest["SMA_50"]:
        print("Observation: The 20-day SMA is below the 50-day SMA.")
        print("This can indicate weaker recent price momentum.")
    else:
        print("Observation: The 20-day and 50-day SMAs are equal.")

    if latest["Close"] > latest["SMA_20"]:
        print("The latest close is above its 20-day moving average.")
    else:
        print("The latest close is below its 20-day moving average.")

    print("Note: Moving-average comparisons are historical observations, not predictions.")


def export_data(data):
    """Export the dataset with calculated indicators to CSV."""
    result = calculate_indicators(data)
    default_path = OUTPUT_DIR / "stock_analysis_results.csv"
    file_name = input(f"Export file path [{default_path}]: ").strip()
    path = Path(file_name) if file_name else default_path
    path.parent.mkdir(parents=True, exist_ok=True)

    try:
        result.to_csv(path, index_label="Date")
        print(f"Analysis exported successfully to: {path}")
    except Exception as exc:
        print(f"Export failed: {exc}")


def display_menu():
    print("\n========== STOCK MARKET ANALYSIS ==========")
    print("1. Download historical data from Yahoo Finance")
    print("2. Load historical data from CSV")
    print("3. Display stock summary and statistics")
    print("4. Calculate and display technical indicators")
    print("5. Plot closing price and moving averages")
    print("6. Plot trading volume")
    print("7. Plot daily returns")
    print("8. Display analysis dashboard")
    print("9. Display correlation heatmap")
    print("10. Analyze recent price trend")
    print("11. Export analysis to CSV")
    print("12. Exit")


def main():
    stock_data = None

    while True:
        display_menu()
        choice = input("Enter your choice (1-12): ").strip()

        if choice == "1":
            stock_data = download_stock_data()
        elif choice == "2":
            stock_data = load_csv_data()
        elif choice == "12":
            print("Thank you for using Stock Market Analysis.")
            break
        elif choice in {"3", "4", "5", "6", "7", "8", "9", "10", "11"}:
            if stock_data is None:
                print("Please download stock data or load a CSV file first.")
                continue

            if choice == "3":
                show_summary(stock_data)
            elif choice == "4":
                indicators = calculate_indicators(stock_data)
                print("\nLatest technical indicator values:")
                print(indicators.tail(10).round(3).to_string())
            elif choice == "5":
                plot_price_and_moving_averages(stock_data)
            elif choice == "6":
                plot_trading_volume(stock_data)
            elif choice == "7":
                plot_daily_returns(stock_data)
            elif choice == "8":
                plot_dashboard(stock_data)
            elif choice == "9":
                plot_correlation_heatmap(stock_data)
            elif choice == "10":
                show_trend(stock_data)
            elif choice == "11":
                export_data(stock_data)
        else:
            print("Invalid choice. Please enter a number from 1 to 12.")


if __name__ == "__main__":
    main()
