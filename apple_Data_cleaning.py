import yfinance as yf
import pandas as pd
import plotly.graph_objects as go


# ==========================
# FETCH DATA FUNCTION
# ==========================

def fetch_stock_data(ticker, raw_filename):
    
    print(f"\nFetching {ticker} Stock Data...\n")
    
    stock = yf.Ticker(ticker)
    
    hist = stock.history(period="5Y")
    
    print("Raw Data Preview:\n")
    print(hist.head())
    
    hist.to_csv(raw_filename)
    
    print(f"\nRaw CSV Saved → {raw_filename}")
    
    return raw_filename


# ==========================
# LOAD CSV FUNCTION
# ==========================

def load_csv(filename):
    
    print("\nLoading CSV...\n")
    
    df = pd.read_csv(filename)
    
    print(df.head())
    
    return df


# ==========================
# REMOVE DUPLICATES
# ==========================

def remove_duplicates(df):
    
    print("\nRemoving Duplicates...\n")
    
    df.drop_duplicates(inplace=True)
    
    return df


# ==========================
# HANDLE NULL VALUES
# ==========================

def handle_null_values(df):
    
    print("\nNull values BEFORE cleaning:\n")
    
    print(df.isnull().sum())
    
    
    # Forward Fill
    df = df.ffill()
    
    
    # Backward Fill
    df = df.bfill()
    
    
    # Fill numeric null with mean
    df.fillna(df.mean(numeric_only=True), inplace=True)
    
    
    print("\nNull values AFTER cleaning:\n")
    
    print(df.isnull().sum())
    
    return df


# ==========================
# SAVE CLEANED CSV
# ==========================

def save_clean_csv(df, filename):
    
    df.to_csv(filename, index=False)
    
    print(f"\nCleaned CSV Saved → {filename}")

def prepare_data(df):
    
    df['Date'] = pd.to_datetime(df['Date'])
    
    df.set_index('Date', inplace=True)
    
    
    df['MA9'] = df['Close'].rolling(9).mean()
    
    df['MA21'] = df['Close'].rolling(21).mean()
    
    return df


# ==========================
# CREATE PROFESSIONAL CHART
# ==========================

def create_chart(df, title):
    
    fig = go.Figure()
    
    
    # Glow effect
    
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
    
    
    # Main Line
    
    fig.add_trace(go.Scatter(
        x=df.index,
        y=df['Close'],
        name="Close Price",
        line=dict(color='#00FFFF', width=2)
    ))

    fig.add_trace(go.Scatter(
        x=df.index,
        y=df['MA21'],
        name="MA21",
        line=dict(color='#FF00FF', width=2)
    ))
    fig.update_layout(
        title=dict(
            text=title,
            font=dict(color='white', size=24)
        ),
        plot_bgcolor='black',
        paper_bgcolor='black',
        font=dict(color='white'),
        xaxis=dict(gridcolor='gray'),
        yaxis=dict(gridcolor='gray')   
    )
    fig.show()


def get_apple_data():
    raw_file = "Apple_raw.csv"
    clean_file = "Apple_cleaned.csv"
    # Fetch
    fetch_stock_data("AAPL", raw_file)
    # Load
    df = load_csv(raw_file)
    # Clean
    df = remove_duplicates(df)
    df = handle_null_values(df)
    
    
    save_clean_csv(df, clean_file)
    

    
    df = prepare_data(df)
    create_chart(df, "Apple Stock Professional Chart")

if __name__ == "__main__":
    get_apple_data()