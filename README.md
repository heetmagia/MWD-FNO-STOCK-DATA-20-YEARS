# Upstox Multi-Ticker Trading Strategy

A comprehensive Python solution for fetching 20-year historical data from Upstox broker for 200+ Indian stocks and generating signal-based trading strategies with weekly and monthly aggregations.

## 📋 Features

- **200+ Tickers**: NSE equity data for major Indian companies
- **20-Year History**: Daily closing prices from the past 20 years
- **Multi-Timeframe Analysis**: Daily, Weekly, and Monthly closing prices
- **Signal Generation**: Automated buy/sell/hold signals using SMA-based strategy
- **CSV Export**: All data saved to organized CSV files
- **Performance Analysis**: Generates detailed performance and signal reports
- **Rate Limited**: Built-in delays to respect API rate limits

## 📁 Folder Structure

```
upstox/
├── get_access_token.py          # OAuth token generator
├── strategy_fetcher.py           # Main data fetching script
├── strategy_analyzer.py          # Report generation and analysis
├── README.md                      # This file
└── strategy_data/               # Generated data folder
    ├── TICKER_daily.csv          # Daily data with signals
    ├── TICKER_weekly.csv         # Weekly data with signals
    ├── TICKER_monthly.csv        # Monthly data with signals
    ├── summary.csv               # Summary statistics
    └── reports/                  # Generated analysis reports
        ├── signal_report_daily_*.csv
        ├── signal_report_weekly_*.csv
        ├── performance_monthly_*.csv
        └── heatmap_*.csv
```

## 🚀 Quick Start

### Step 1: Get OAuth Access Token

```bash
python get_access_token.py
```

This will:
1. Open your browser for Upstox authorization
2. Request necessary permissions
3. Save the access token to `access_token.txt`
4. Display the token for you to copy

### Step 2: Update Access Token

Edit `strategy_fetcher.py` and replace:
```python
ACCESS_TOKEN = "YOUR_ACCESS_TOKEN_HERE"
```

With your actual token from Step 1.

### Step 3: Fetch Historical Data

```bash
python strategy_fetcher.py
```

This will:
1. Fetch 20 years of daily data for all 208 tickers
2. Calculate moving average signals (SMA 20/50)
3. Aggregate to weekly and monthly closes
4. Save all data to CSV files
5. Generate summary statistics

### Step 4: Analyze Results

```bash
python strategy_analyzer.py
```

This will:
1. Generate signal reports (buy/sell/hold signals)
2. Calculate performance metrics
3. Create heatmap data for visualization
4. Save all reports to `strategy_data/reports/`

## 📊 Data Output

### CSV Files for Each Ticker

Each ticker generates 3 CSV files:

#### TICKER_daily.csv
```
date,open,high,low,close,volume,oi,sma_20,sma_50,signal,returns
2025-01-20,2500.0,2550.0,2490.0,2540.0,1000000,0,2515.5,2520.3,1,0.79
...
```

#### TICKER_weekly.csv
- Weekly aggregation of daily data
- Last trading day of week as close

#### TICKER_monthly.csv
- Monthly aggregation of daily data
- Last trading day of month as close

### Columns Explanation

| Column | Description |
|--------|-------------|
| date | Trading date |
| open | Opening price |
| high | Highest price in period |
| low | Lowest price in period |
| close | Closing price |
| volume | Trading volume |
| sma_20 | 20-period Simple Moving Average |
| sma_50 | 50-period Simple Moving Average |
| signal | Trading signal: 1 (Buy), 0 (Hold), -1 (Sell) |
| returns | Daily/Weekly/Monthly percentage return |

## 📈 Signal Generation Logic

The current strategy uses a simple moving average crossover:

```
IF close > SMA(20):
    Signal = 1 (BUY)
ELSE IF close < SMA(50):
    Signal = -1 (SELL)
ELSE:
    Signal = 0 (HOLD)
```

### Customizing Signals

Edit the `calculate_signals()` method in `strategy_fetcher.py` to implement your own strategy:

```python
def calculate_signals(self, df: pd.DataFrame) -> pd.DataFrame:
    df_copy = df.copy()
    
    # Your custom signal logic here
    # Example: RSI-based strategy
    df_copy['rsi'] = calculate_rsi(df_copy['close'])
    df_copy['signal'] = 0
    df_copy.loc[df_copy['rsi'] < 30, 'signal'] = 1  # Buy oversold
    df_copy.loc[df_copy['rsi'] > 70, 'signal'] = -1  # Sell overbought
    
    return df_copy
```

## 📋 Ticker List

The strategy includes all 208 tickers from major indices:

- **Banking**: HDFCBANK, ICICIBANK, AXIS, SBIN, KOTAKBANK, etc.
- **IT**: INFY, TCS, WIPRO, HCLTECH, TECHM, KPITTECH, etc.
- **Energy**: RELIANCE, ONGC, BPCL, HINDPETRO, IOC, etc.
- **Pharmaceuticals**: DRREDDY, SUNPHARMA, CIPLA, AUROPHARMA, LUPIN, etc.
- **FMCG**: HUL, BRITANNIA, NESTLEIND, MARICO, DABUR, etc.
- **Autos**: MARUTI, M&M, BAJAJ-AUTO, HEROMOTOCO, TVSMOTOR, etc.
- **And 150+ more companies**

## ⚙️ Configuration

### Modify Time Period

Edit `strategy_fetcher.py`:

```python
# Change from 20 years to other period
daily_df = fetcher.fetch_historical_data(ticker, years=10)
```

### Adjust Moving Average Periods

Edit the `calculate_signals()` method:

```python
df_copy['sma_20'] = df_copy['close'].rolling(window=50, min_periods=1).mean()  # Change window
df_copy['sma_50'] = df_copy['close'].rolling(window=200, min_periods=1).mean()
```

### Change Data Intervals

The Upstox API supports multiple intervals:
```python
params = {
    "interval": "day",    # "day", "5minute", "15minute", "30minute", "60minute"
    ...
}
```

## 🔍 Reports Generated

### Signal Report
Shows current buy/sell/hold signals for each ticker:
```
ticker,date,close,signal,signal_name,returns
HDFCBANK,2025-01-20,1850.50,1,BUY,0.45
INFY,2025-01-20,2100.00,-1,SELL,-0.25
```

### Performance Report
Shows performance metrics and top performers:
```
ticker,records,current_price,high_52w,low_52w,avg_volume,total_return,volatility
HDFCBANK,5000,1850.50,2100.00,1600.00,500000,45.50,2.15
```

## 🔐 Security Notes

⚠️ **Important**: 
- Never commit `access_token.txt` to version control
- Keep your API credentials secure
- Use `.gitignore`:
```
access_token.txt
strategy_data/
*.pyc
__pycache__/
```

## 🐛 Troubleshooting

### No Data Returned
- Verify access token is valid
- Check if ticker symbol is correct
- Ensure internet connection is active

### Rate Limit Errors
- Increase the `time.sleep()` value in `strategy_fetcher.py`
- Run script during off-market hours

### Memory Issues with Large Data
- Process tickers in batches
- Use `dask` library for out-of-core processing

## 📚 API Reference

### Upstox Historical Candle API
```
GET /v2/historical-candle
Query Parameters:
- instrument_key: NSE_EQ|SYMBOL
- interval: day, 5minute, 15minute, etc.
- from_date: YYYY-MM-DD
- to_date: YYYY-MM-DD
```

## 🔄 Next Steps

1. **Backtest Strategy**: Use the generated CSV files with backtesting libraries
2. **Live Trading**: Connect to Upstox API for paper or live trading
3. **Visualization**: Create dashboards using Plotly, Dash, or Tableau
4. **Risk Management**: Implement position sizing and stop-loss logic
5. **ML Models**: Train machine learning models on historical signals

## 💡 Example: Using the Data

```python
import pandas as pd

# Load data
df = pd.read_csv('strategy_data/HDFCBANK_daily.csv')

# Buy signals
buy_signals = df[df['signal'] == 1]
print(f"Buy signals: {len(buy_signals)}")

# Winning trades (positive returns on buy signals)
winning_trades = buy_signals[buy_signals['returns'] > 0]
print(f"Win rate: {len(winning_trades) / len(buy_signals) * 100:.2f}%")

# Plot
import matplotlib.pyplot as plt
plt.plot(df['date'], df['close'])
plt.scatter(buy_signals['date'], buy_signals['close'], color='green', marker='^')
plt.show()
```

## 📞 Support

For issues with:
- **Data Fetching**: Check Upstox API documentation
- **Script Errors**: Review error messages and logs
- **Strategy Logic**: Modify `calculate_signals()` method

## 📄 License

This project is provided as-is for educational and personal use.

## 🤝 Contributing

Suggestions for improvements:
- Add more indicators (RSI, MACD, Bollinger Bands)
- Implement machine learning signals
- Add sector analysis
- Create visualization dashboards

---

**Last Updated**: January 2026
**Python Version**: 3.8+
**Requirements**: pandas, numpy, requests
