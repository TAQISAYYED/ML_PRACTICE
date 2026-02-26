import yfinance as yf
import pandas as pd


def apple_skew_std():

    print("\nFetching Apple 1 Year Stock Data...\n")

    ticker = "AAPL"

    data = yf.Ticker(ticker)

    df = data.history(period="1y")

    print("Preview Data:\n")

    print(df.head())


    # ==========================
    # CLEAN DATA
    # ==========================

    df = df.ffill()
    df = df.bfill()


    # ==========================
    # CALCULATE SKEWNESS & STD
    # ==========================

    skewness = df['Close'].skew()

    std_dev = df['Close'].std()


    # ==========================
    # PRINT RESULTS
    # ==========================

    print("\nResults:\n")

    print(f"Skewness of Apple Stock Price = {skewness:.2f}")

    print(f"Standard Deviation of Apple Stock Price = {std_dev:.2f}")


# Run

if __name__ == "__main__":
    apple_skew_std()