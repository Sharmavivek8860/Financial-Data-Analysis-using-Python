# --------------------------------------------------------------------------
# PROJECT 1: Financial Data Analysis using Python
# --------------------------------------------------------------------------
#
# 🔹 Concept:
# This project focuses on analyzing real-world stock market data (e.g., NIFTY,
# TCS, RELIANCE) using Python. We use libraries like Pandas, NumPy, and
# Matplotlib to fetch, clean, analyze, and visualize stock data.
#
# 🔹 Keywords:
# "Stock market analysis, data visualization, correlation matrix, Python,
# Pandas, NumPy, portfolio diversification."
#
# 🔹 How to Run:
# 1. Make sure you have Python installed.
# 2. Install the required libraries by running this in your terminal:
#    pip install pandas numpy matplotlib yfinance seaborn
# 3. Run this script from your terminal:
#    python financial_analysis.py
#
# --------------------------------------------------------------------------

import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def analyze_stocks(tickers, start_date, end_date):
    """
    Fetches, analyzes, and visualizes stock data for the given tickers.
    """
    print(f"Fetching data for {', '.join(tickers)}...")
    # --- 1. Fetch Stock Data ---
    # Use the yfinance library to fetch historical market data for multiple stocks.
    # We are specifically interested in the 'Adj Close' price, which accounts for
    # dividends and stock splits.
    try:
        # FIX: The yfinance library now defaults to auto_adjust=True, which means
        # the adjusted price is in the 'Close' column, not 'Adj Close'.
        data = yf.download(tickers, start=start_date, end=end_date)['Close']
        if data.empty:
            print("Error: No data fetched. Check ticker symbols and date range.")
            return
        # Drop any rows with missing data to ensure our calculations are accurate.
        data.dropna(inplace=True)
    except Exception as e:
        print(f"An error occurred while fetching data: {e}")
        return

    print("Data fetched successfully. Performing analysis...")

    # --- 2. Calculate Daily Returns ---
    # Daily returns are the percentage change in price from one day to the next.
    # This is a key metric for understanding volatility and performance.
    daily_returns = data.pct_change().dropna()

    # --- 3. Calculate Moving Averages ---
    # Moving averages smooth out price data to help identify trends.
    # We'll calculate the 50-day (short-term) and 200-day (long-term) moving averages.
    short_window = 50
    long_window = 200
    moving_averages = pd.DataFrame()
    for ticker in tickers:
        moving_averages[f'{ticker}_MA{short_window}'] = data[ticker].rolling(window=short_window).mean()
        moving_averages[f'{ticker}_MA{long_window}'] = data[ticker].rolling(window=long_window).mean()

    # --- 4. Analyze Correlations ---
    # The correlation matrix shows how different stocks move in relation to each other.
    # A value close to 1 means they move together; close to -1 means they move opposite.
    # This is crucial for understanding portfolio diversification.
    correlation_matrix = daily_returns.corr()
    print("\n--- Correlation Matrix ---")
    print(correlation_matrix)
    print("-" * 28 + "\n")


    # --- 5. Visualization ---
    print("Generating visualizations...")
    plt.style.use('seaborn-v0_8-darkgrid')

    # Plot 1: Closing Prices and Moving Averages for a single stock
    main_stock = tickers[1] # Let's focus on the first actual stock (not the index)
    plt.figure(figsize=(14, 7))
    plt.plot(data[main_stock], label=f'{main_stock} Close Price', alpha=0.8)
    plt.plot(moving_averages[f'{main_stock}_MA{short_window}'], label=f'{short_window}-Day Moving Average', linestyle='--')
    plt.plot(moving_averages[f'{main_stock}_MA{long_window}'], label=f'{long_window}-Day Moving Average', linestyle='--')
    plt.title(f'Price Trend and Moving Averages for {main_stock}', fontsize=16)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Price (INR)', fontsize=12)
    plt.legend()
    plt.show()

    # Plot 2: Daily Returns Distribution (Volatility)
    plt.figure(figsize=(14, 7))
    for ticker in tickers:
        sns.histplot(daily_returns[ticker], kde=True, label=ticker, bins=50, alpha=0.6)
    plt.title('Daily Returns Distribution (Volatility)', fontsize=16)
    plt.xlabel('Daily Return', fontsize=12)
    plt.ylabel('Frequency', fontsize=12)
    plt.legend()
    plt.show()

    # Plot 3: Correlation Matrix Heatmap
    plt.figure(figsize=(10, 8))
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=.5)
    plt.title('Stock Correlation Matrix', fontsize=16)
    plt.show()

    print("Analysis complete.")


if __name__ == '__main__':
    # Define the stocks to analyze: NIFTY 50 Index, TCS, and Reliance Industries
    # Note: Ticker symbols for Indian stocks on Yahoo Finance end with '.NS'
    stock_tickers = ['^NSEI', 'TCS.NS', 'RELIANCE.NS']
    start_date = '2020-01-01'
    end_date = '2023-12-31'
    analyze_stocks(stock_tickers, start_date, end_date)

# --------------------------------------------------------------------------
# 🔹 Interview Example (how you’d explain it):
# “I worked on a project analyzing financial data using Python where I fetched
# stock price data through the Yahoo Finance API, calculated key metrics like
# daily returns and moving averages, and visualized price movements. I also used
# correlation matrices to study diversification benefits in multi-stock portfolios,
# which helped me understand how quantitative methods can be applied in
# investment decision-making.”
# --------------------------------------------------------------------------



