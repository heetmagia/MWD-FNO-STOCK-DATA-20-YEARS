# 🚀 SETUP GUIDE - Upstox Multi-Ticker Trading Strategy

## ⚡ Quick Start (5 minutes)

### 1. Install Python Packages
```bash
pip install -r requirements.txt
```

### 2. Get Access Token
```bash
python get_access_token.py
```
- Opens browser for Upstox authorization
- Saves token to `access_token.txt`

### 3. Update Configuration
Edit `strategy_fetcher.py` line 15:
```python
ACCESS_TOKEN = "paste_your_token_here"
```

### 4. Fetch Data
```bash
python strategy_fetcher.py
```
- Downloads 20 years of data for 208 tickers
- Generates daily, weekly, monthly closes
- Calculates buy/sell signals
- Saves to CSV files
**Expected time: 15-30 minutes**

### 5. Analyze Results
```bash
python strategy_analyzer.py
```
- Generates signal reports
- Performance analysis
- Creates heatmap data

## 📁 What Gets Created

```
strategy_data/
├── HDFCBANK_daily.csv      # Daily closing prices + signals
├── HDFCBANK_weekly.csv     # Weekly closing prices + signals
├── HDFCBANK_monthly.csv    # Monthly closing prices + signals
├── (repeat for all 208 tickers)
├── summary.csv             # Overview of all data
└── reports/
    ├── signal_report_daily_20250120.csv
    ├── signal_report_weekly_20250120.csv
    ├── performance_monthly_20250120.csv
    └── heatmap_20250120.csv
```

## 🔧 Configuration Options

### Change Time Period
Edit `strategy_fetcher.py` line 319:
```python
daily_df = fetcher.fetch_historical_data(ticker, years=10)  # 10 years instead of 20
```

### Change Moving Average Periods
Edit `strategy_fetcher.py` in `calculate_signals()` method:
```python
df_copy['sma_20'] = df_copy['close'].rolling(window=50, min_periods=1).mean()
df_copy['sma_50'] = df_copy['close'].rolling(window=200, min_periods=1).mean()
```

### Use Configuration File
Edit `config.py` and use it in your scripts:
```python
from config import SIGNAL_CONFIG
sma_short = SIGNAL_CONFIG['sma_short']
sma_long = SIGNAL_CONFIG['sma_long']
```

## 📊 Understanding the Data

### Daily CSV Example
```
date,open,high,low,close,volume,oi,sma_20,sma_50,signal,returns
2024-12-31,2500.0,2550.0,2490.0,2540.0,1000000,0,2515.5,2520.3,1,0.79
2025-01-01,2540.0,2580.0,2535.0,2570.0,1100000,0,2525.2,2528.1,1,1.18
2025-01-02,2570.0,2600.0,2565.0,2590.0,950000,0,2535.1,2535.0,1,0.78
```

### Column Meanings
- **signal**: 1=Buy, 0=Hold, -1=Sell
- **returns**: % change from previous close
- **sma_20**: 20-period moving average
- **sma_50**: 50-period moving average

## 🎯 Example: Load and Analyze

```python
import pandas as pd

# Load HDFC Bank daily data
df = pd.read_csv('strategy_data/HDFCBANK_daily.csv')

# Latest signal
latest = df.iloc[-1]
print(f"Price: {latest['close']}")
print(f"Signal: {['SELL', 'HOLD', 'BUY'][int(latest['signal']) + 1]}")

# Recent buy signals
buys = df[df['signal'] == 1].tail(5)
print(f"\nLast 5 buy signals:\n{buys[['date', 'close']]}")

# Performance metrics
returns = df['returns'].dropna()
print(f"\nAverage daily return: {returns.mean():.2f}%")
print(f"Volatility: {returns.std():.2f}%")
print(f"Win rate: {(returns > 0).sum() / len(returns) * 100:.1f}%")
```

## 🐛 Troubleshooting

### "No data for TICKER"
- Ticker might not be listed on NSE
- Check ticker symbol spelling
- Verify with Upstox instrument search

### "401 Unauthorized"
- Access token is invalid
- Run `python get_access_token.py` again
- Ensure token is correctly copied to script

### "Empty DataFrame"
- Check internet connection
- Verify Upstox API is accessible
- Try reducing the number of tickers

### "Rate limit exceeded"
- Increase delay in `strategy_fetcher.py` line 50:
```python
time.sleep(1.0)  # Increase from 0.5 to 1.0 second
```

## 📈 Next Steps

### 1. Customize Strategy
Edit `calculate_signals()` in `strategy_fetcher.py`:
```python
def calculate_signals(self, df):
    # Implement your own logic
    # Example: RSI, MACD, Bollinger Bands
    pass
```

### 2. Backtesting
Use generated CSV files with backtesting frameworks:
```bash
pip install backtrader
python backtest_strategy.py
```

### 3. Visualization
Create charts and dashboards:
```bash
pip install plotly dash
python create_dashboard.py
```

### 4. Live Trading
Connect to Upstox API for paper trading:
```python
from upstox import Client
client = Client(api_key=API_KEY, access_token=ACCESS_TOKEN)
# Place orders based on signals
```

## 🔐 Security Checklist

- [ ] Never commit `access_token.txt` to git
- [ ] Add to `.gitignore`:
```
access_token.txt
strategy_data/
*.pyc
__pycache__/
.env
```
- [ ] Keep credentials private
- [ ] Use environment variables for sensitive data

## 📞 Need Help?

1. **Check README.md** - Comprehensive documentation
2. **Review error messages** - Usually clear about what went wrong
3. **Test with one ticker first**:
```python
fetcher = UpstoxDataFetcher(ACCESS_TOKEN)
df = fetcher.fetch_historical_data("HDFCBANK", years=1)
```

## 🎓 Learning Resources

- [Upstox API Documentation](https://upstox.com/developer/api)
- [Pandas Documentation](https://pandas.pydata.org/)
- [Technical Analysis Indicators](https://www.investopedia.com/terms/t/technical-analysis.asp)

## 💡 Tips

✓ Start with fewer tickers to test
✓ Run script during market hours for latest data
✓ Combine multiple timeframes for better signals
✓ Always validate backtest results on recent data
✓ Consider multiple indicators, not just SMA

---

**Ready? Run this to get started:**
```bash
python quickstart.py
```

**Then follow the prompts!**
