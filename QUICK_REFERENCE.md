# 🚀 QUICK REFERENCE - Upstox Trading Strategy

## ⚡ Quick Commands

```bash
# 1. Install packages
pip install -r requirements.txt

# 2. Get access token (runs browser OAuth flow)
python get_access_token.py

# 3. Fetch 20-year data for 208 tickers
python strategy_fetcher.py

# 4. Generate reports and analysis
python strategy_analyzer.py

# 5. Load and analyze data in Python
python data_loader.py
```

---

## 📊 Using the Data Loader

```python
from data_loader import DataLoader

loader = DataLoader()

# Load single ticker
df = loader.load_ticker_data('HDFCBANK', 'daily')

# Get latest signal
signal = loader.get_latest_signal('HDFCBANK')
# Returns: {'ticker': 'HDFCBANK', 'date': ..., 'close': 2500.0, 'signal': 1, 'signal_name': 'BUY'}

# Get all BUY signals
buy_signals = loader.get_buy_signals('daily')

# Get all SELL signals
sell_signals = loader.get_sell_signals('daily')

# Performance metrics
perf = loader.get_ticker_performance('HDFCBANK', 'daily')
# Returns: {'total_return': 45.5, 'volatility': 2.15, 'win_rate': 52.3, ...}

# Compare multiple tickers
comparison = loader.compare_tickers(['HDFCBANK', 'INFY', 'TCS'], metric='total_return')

# Get summary
summary = loader.get_summary()
```

---

## 📁 File Structure

```
strategy_data/
├── TICKER_daily.csv       ← Daily prices + signals for each ticker
├── TICKER_weekly.csv      ← Weekly aggregated closes
├── TICKER_monthly.csv     ← Monthly aggregated closes
├── summary.csv            ← All tickers overview
└── reports/
    ├── signal_report_daily_*.csv     ← Current buy/sell signals
    ├── performance_monthly_*.csv     ← Performance analysis
    └── heatmap_*.csv                 ← Visualization data
```

---

## 📈 CSV Column Reference

| Column | Type | Description |
|--------|------|-------------|
| date | datetime | Trading date |
| open | float | Opening price |
| high | float | High price in period |
| low | float | Low price in period |
| close | float | Closing price |
| volume | int | Trading volume |
| oi | int | Open interest |
| sma_20 | float | 20-period moving average |
| sma_50 | float | 50-period moving average |
| signal | int | 1=BUY, 0=HOLD, -1=SELL |
| returns | float | % change from previous |

---

## 🎯 Signal Meanings

```
signal = 1   → BUY   (Price above 20-period MA)
signal = 0   → HOLD  (No clear signal)
signal = -1  → SELL  (Price below 50-period MA)
```

---

## 📊 Example: Quick Analysis

```python
import pandas as pd

# Load data
df = pd.read_csv('strategy_data/HDFCBANK_daily.csv')

# Basic stats
print(f"Total records: {len(df)}")
print(f"Price range: {df['close'].min():.2f} - {df['close'].max():.2f}")
print(f"Current price: {df['close'].iloc[-1]:.2f}")

# Signal distribution
print(f"Buy signals: {(df['signal'] == 1).sum()}")
print(f"Sell signals: {(df['signal'] == -1).sum()}")

# Returns analysis
returns = df['returns'].dropna()
print(f"Avg return: {returns.mean():.2f}%")
print(f"Volatility: {returns.std():.2f}%")
print(f"Win rate: {(returns > 0).sum() / len(returns) * 100:.1f}%")

# Last 5 rows
print(df[['date', 'close', 'signal']].tail())
```

---

## 🔧 Configuration Changes

### Change Signal Logic
Edit `strategy_fetcher.py` → `calculate_signals()` method

### Change MA Periods
Edit `config.py` → `SIGNAL_CONFIG`
```python
'sma_short': 20,  # Change to your value
'sma_long': 50    # Change to your value
```

### Change Time Period
Edit `strategy_fetcher.py` line 319
```python
fetcher.fetch_historical_data(ticker, years=10)  # Change from 20
```

### Change Data Interval
Edit `strategy_fetcher.py` → `DATA_CONFIG`
```python
'interval': 'day'  # 'day', '5minute', '15minute', '60minute'
```

---

## 🐛 Troubleshooting

| Error | Solution |
|-------|----------|
| "401 Unauthorized" | Run `python get_access_token.py` again |
| "No data for TICKER" | Check ticker spelling in TICKERS dict |
| "FileNotFoundError" | Run `strategy_fetcher.py` first |
| "Rate limit exceeded" | Increase `time.sleep()` delay |
| "Empty DataFrame" | Check internet, verify Upstox API access |

---

## 📈 Top Performers (Example Output)

```
RELIANCE    | Total Return: +850.30%
INFY        | Total Return: +650.15%
TCS         | Total Return: +520.45%
HDFCBANK    | Total Return: +450.80%
ITC         | Total Return: +380.25%
```

---

## 🟢 Current Buy Signals (Example)

```
INFY        | Price: 2100.00 | Signal: BUY   | Return: +0.45%
TCS         | Price: 3850.50 | Signal: BUY   | Return: +1.20%
HDFCBANK    | Price: 1850.00 | Signal: HOLD  | Return: -0.15%
WIPRO       | Price: 450.75  | Signal: SELL  | Return: -0.85%
```

---

## 💾 Accessing Data Programmatically

### Using Pandas
```python
import pandas as pd

# Load CSV
df = pd.read_csv('strategy_data/HDFCBANK_daily.csv')

# Filter by signal
buys = df[df['signal'] == 1]
sells = df[df['signal'] == -1]

# Recent data
recent = df.tail(30)  # Last 30 trading days

# Export to Excel
df.to_excel('my_data.xlsx', index=False)
```

### Using NumPy
```python
import numpy as np

# Get close prices
closes = np.array(df['close'])

# Calculate returns
returns = np.diff(closes) / closes[:-1] * 100
```

---

## 📊 Data Download Times

| Tickers | Estimated Time |
|---------|----------------|
| 1 ticker | ~5 seconds |
| 10 tickers | ~50 seconds |
| 50 tickers | ~4 minutes |
| 100 tickers | ~8 minutes |
| 208 tickers | ~20-30 minutes |

---

## 🎓 Signal Strategy Logic

```
IF close > SMA(20):
    signal = 1 (BUY)
ELIF close < SMA(50):
    signal = -1 (SELL)
ELSE:
    signal = 0 (HOLD)
```

---

## 🔒 Security Checklist

- ✅ Tokens stored in `access_token.txt` (don't commit)
- ✅ `.gitignore` configured for sensitive files
- ✅ API credentials in `config.py` (don't commit)
- ✅ Use environment variables for production

---

## 📱 Quick Tips

1. **Start Small**: Test with 5-10 tickers first
2. **Verify Data**: Cross-check with Upstox app
3. **Combine Timeframes**: Use daily + weekly for confirmation
4. **Check Trends**: Review 52-week highs/lows
5. **Monitor Volume**: High volume = stronger signals
6. **Avoid Weekends**: Market closed Saturday-Sunday
7. **Holiday Calendar**: Check NSE holidays

---

## 🚀 Next Steps

1. **Backtest**: Use CSV data with backtesting framework
2. **Visualize**: Create charts with Plotly/Matplotlib
3. **Automate**: Schedule script with cron/Task Scheduler
4. **Alert**: Email/SMS notifications on signals
5. **Trade**: Paper trading before live

---

## 📞 Getting Help

- **Data Issues**: Check Upstox API documentation
- **Code Errors**: Read error message and check line number
- **Logic Questions**: Review `calculate_signals()` method
- **Configuration**: See `config.py` for all options

---

## ✨ Key Files

| File | Purpose |
|------|---------|
| `strategy_fetcher.py` | Main data fetching script |
| `strategy_analyzer.py` | Generates reports |
| `data_loader.py` | Load and analyze data |
| `config.py` | Configuration options |
| `get_access_token.py` | Get OAuth token |
| `README.md` | Full documentation |

---

## 💡 Pro Tips

✓ Run during market hours for latest data
✓ Use weekly/monthly for trend confirmation
✓ Combine with fundamental analysis
✓ Set stop-loss at 2-3% below entry
✓ Take profit at 5-10% above entry
✓ Position size: 1-2% of capital per trade

---

**Version:** 1.0
**Updated:** January 2026
**Status:** Production Ready ✓
