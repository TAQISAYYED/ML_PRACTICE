import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objects as go


def get_BTCUSD_data():

    print("\nFetching Reliance NSE Data...\n")

    ticker_symbol = "BTCUSD"

    BTCUSD = yf.Ticker(ticker_symbol)

    # Fetch historical data
    hist = BTCUSD.history(period="180d")

    print(hist[['Open', 'High', 'Low', 'Close', 'Volume']])


    # Moving averages
    hist['MA9'] = hist['Close'].rolling(window=9).mean()
    hist['MA21'] = hist['Close'].rolling(window=21).mean()


    # Trend Logic
    hist['uptrend'] = np.where(hist['Close'] > hist['MA21'], 1, 0)
    hist['upcross'] = np.where(
        (hist['uptrend'] == 1) &
        (hist['uptrend'].shift(1) == 0),
        hist['Close'], 0
    )

    hist['downtrend'] = np.where(hist['Close'] < hist['MA21'], 1, 0)
    hist['downcross'] = np.where(
        (hist['downtrend'] == 1) &
        (hist['downtrend'].shift(1) == 0),
        hist['Close'], 0
    )

    total_profit = 0
    start_price = None

    print("\nBuy / Sell Signals\n")
    for i in range(1, len(hist)):
        if hist['upcross'].iloc[i] != 0:
            start_price = hist['upcross'].iloc[i]
            print(f"BUY : {hist.index[i].date()}  Price : ₹{start_price:.2f}")
        if hist['downcross'].iloc[i] != 0 and start_price is not None:
            end_price = hist['downcross'].iloc[i]
            profit = end_price - start_price
            total_profit += profit
            print(f"SELL: {hist.index[i].date()}  Price : ₹{end_price:.2f}")
            print(f"Profit: ₹{profit:.2f}")
            print(f"Profit %: {(profit/start_price)*100:.2f}%\n")
            start_price = None
    print("Total Profit =", round(total_profit, 2))


    hist.to_csv("BTCUSD.csv")
    print("\nCSV Saved: BTCUSD.csv")
    fig = go.Figure()
    fig.add_trace(go.Scatter(

        x=hist.index,

        y=hist['Close'],

        mode='lines',

        line=dict(color='rgba(0,255,255,0.2)', width=12),

        showlegend=False,

        hoverinfo='skip'

    ))


    fig.add_trace(go.Scatter(

        x=hist.index,

        y=hist['Close'],

        mode='lines',

        line=dict(color='rgba(0,255,255,0.4)', width=8),

        showlegend=False,

        hoverinfo='skip'

    ))


    fig.add_trace(go.Scatter(

        x=hist.index,

        y=hist['Close'],

        mode='lines',

        line=dict(color='rgba(0,255,255,0.7)', width=4),

        showlegend=False,

        hoverinfo='skip'

    ))


    # Main Close Line

    fig.add_trace(go.Scatter(

        x=hist.index,

        y=hist['Close'],

        mode='lines',

        name='Close Price',

        line=dict(color='#00FFFF', width=2)

    ))


    # MA21 Line

    fig.add_trace(go.Scatter(

        x=hist.index,

        y=hist['MA21'],

        mode='lines',

        name='MA21',

        line=dict(color='#FF00FF', width=2)

    ))


    # Buy markers

    fig.add_trace(go.Scatter(

        x=hist.index,

        y=hist['upcross'],

        mode='markers',

        name='BUY',

        marker=dict(color='lime', size=10, symbol='triangle-up')

    ))


    # Sell markers

    fig.add_trace(go.Scatter(

        x=hist.index,

        y=hist['downcross'],

        mode='markers',

        name='SELL',

        marker=dict(color='red', size=10, symbol='triangle-down')

    ))


    # Layout

    fig.update_layout(

        title=dict(

            text=" BTCUSD NSE Stock (Professional Trading Chart)",

            font=dict(color='white', size=24)

        ),

        xaxis=dict(

            title="Date",

            color='white',

            gridcolor='rgba(255,255,255,0.1)'

        ),

        yaxis=dict(

            title="Price ₹",

            color='white',

            gridcolor='rgba(255,255,255,0.1)'

        ),

        plot_bgcolor='black',

        paper_bgcolor='black',

        font=dict(color='white'),

        hovermode='x'

    )


    fig.show()


if __name__ == "__main__":
    get_BTCUSD_data()