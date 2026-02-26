import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objects as go


def get_NVDA_data():
    print("\nFetching NVIDIA Stock Data...\n")
    ticker_symbol = "NVDA"
    nvda = yf.Ticker(ticker_symbol)

    # ==========================
    # DOWNLOAD DATA
    # ==========================

    hist = nvda.history(period="5Y")

    print("Raw Data Preview:\n")

    print(hist.head())


    # ==========================
    # SAVE RAW CSV
    # ==========================

    hist.to_csv("NVDA_raw.csv")

    print("\nRaw CSV Saved → NVDA_raw.csv")


    # ==========================
    # LOAD CSV
    # ==========================

    df = pd.read_csv("NVDA_raw.csv")

    print("\nLoaded CSV Preview:\n")

    print(df.head())


    # ==========================
    # DATA CLEANING (Pandas 3 FIX)
    # ==========================

    print("\nCleaning Data...\n")


    # Remove duplicates
    df.drop_duplicates(inplace=True)


    print("Null values BEFORE cleaning:\n")

    print(df.isnull().sum())


    # Forward fill (NEW METHOD)
    df = df.ffill()


    # Backward fill
    df = df.bfill()


    # Fill remaining numeric null with mean
    df.fillna(df.mean(numeric_only=True), inplace=True)


    print("\nNull values AFTER cleaning:\n")

    print(df.isnull().sum())


    # ==========================
    # SAVE CLEANED CSV
    # ==========================

    df.to_csv("NVDA_cleaned.csv", index=False)

    print("\nCleaned CSV Saved → NVDA_cleaned.csv")


    # ==========================
    # PREPARE DATA FOR GRAPH
    # ==========================

    df['Date'] = pd.to_datetime(df['Date'])

    df.set_index('Date', inplace=True)


    # Moving averages

    df['MA9'] = df['Close'].rolling(9).mean()

    df['MA21'] = df['Close'].rolling(21).mean()


    # ==========================
    # PROFESSIONAL GLOW CHART
    # ==========================

    fig = go.Figure()


    # Glow layers

    fig.add_trace(go.Scatter(

        x=df.index,
        y=df['Close'],
        mode='lines',
        line=dict(color='rgba(0,255,255,0.2)', width=12),
        showlegend=False

    ))


    fig.add_trace(go.Scatter(

        x=df.index,
        y=df['Close'],
        mode='lines',
        line=dict(color='rgba(0,255,255,0.4)', width=8),
        showlegend=False

    ))


    fig.add_trace(go.Scatter(

        x=df.index,
        y=df['Close'],
        mode='lines',
        line=dict(color='rgba(0,255,255,0.7)', width=4),
        showlegend=False

    ))


    # Main Close Line

    fig.add_trace(go.Scatter(

        x=df.index,
        y=df['Close'],
        mode='lines',
        name='NVDA Close Price',
        line=dict(color='#00FFFF', width=2)

    ))


    # MA21 Line

    fig.add_trace(go.Scatter(

        x=df.index,
        y=df['MA21'],
        mode='lines',
        name='MA21',
        line=dict(color='#FF00FF', width=2)

    ))


    # Layout

    fig.update_layout(

        title=dict(
            text="NVIDIA Stock Professional Chart",
            font=dict(color='white', size=24)
        ),

        plot_bgcolor='black',

        paper_bgcolor='black',

        font=dict(color='white'),

        xaxis=dict(
            title="Date",
            gridcolor='gray'
        ),

        yaxis=dict(
            title="Price ($)",
            gridcolor='gray'
        )

    )


    fig.show()


# ==========================
# RUN PROGRAM
# ==========================

if __name__ == "__main__":

    get_NVDA_data()