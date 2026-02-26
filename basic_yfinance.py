import yfinance as yf
import matplotlib.pyplot as plt

# Define the ticker symbol (e.g., Apple Inc.)
ticker_symbol = 'BTCUSD'

# Download historical data for the last 1 year
data = yf.download(ticker_symbol, period='3Y')

# Display the first few rows of the data
print(f"Displaying the first 5 rows of {ticker_symbol} data:")
print(data.head())

"""Now, let's plot the closing price of the stock."""

# Plot the closing price
plt.figure(figsize=(12, 6))
plt.plot(data['Close'])
plt.title(f'{ticker_symbol} Stock Closing Price (Last 180 days)')
plt.xlabel('Date')
plt.ylabel('Closing Price (USD)')
plt.grid(True)
plt.show()