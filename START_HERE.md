# 🎯 START HERE - Master Instructions

## ⚡ 5-Minute Quick Start

### **Step 1: Install** (Run once)
```bash
pip install -r requirements.txt
```

### **Step 2: Get Token** (Run once)
```bash
python get_access_token.py
```
- Browser will open
- Complete Upstox authorization
- Token saved to `access_token.txt`
- **Copy the token and follow on-screen instructions**

### **Step 3: Update Token** (Edit one file)
Edit `strategy_fetcher.py` line 15:
```python
ACCESS_TOKEN = "paste_your_token_here"
```

### **Step 4: Fetch Data** (Takes 20-30 minutes)
```bash
python strategy_fetcher.py
```
- Downloads 20 years of data for 208 tickers
- Creates daily, weekly, monthly CSVs
- Calculates signals automatically
- Saves to `strategy_data/` folder

### **Step 5: Analyze** (Takes 2-3 minutes)
```bash
python strategy_analyzer.py
```
- Generates reports
- Creates visualizations
- Saves to `strategy_data/reports/`

## ✅ Done! Your data is ready.

---

## 📁 What Gets Created

```
strategy_data/
├── HDFCBANK_daily.csv       ← Daily data with signals
├── HDFCBANK_weekly.csv      ← Weekly data with signals
├── HDFCBANK_monthly.csv     ← Monthly data with signals
├── ... (repeat for all 208 tickers)
├── summary.csv              ← All tickers overview
└── reports/
    ├── signal_report_*.csv  ← Current buy/sell signals
    ├── performance_*.csv    ← Performance metrics
    └── heatmap_*.csv        ← Visualization data
```

---

## 🚀 Using Your Data

### **Option 1: Excel** (Simplest)
1. Open any CSV file from `strategy_data/` in Excel
2. View prices and signals
3. Sort/filter as needed

### **Option 2: Python**
```python
import pandas as pd

# Load data
df = pd.read_csv('strategy_data/HDFCBANK_daily.csv')

# View latest signal
latest = df.iloc[-1]
print(f"Price: {latest['close']:.2f}")
print(f"Signal: {['SELL', 'HOLD', 'BUY'][int(latest['signal']) + 1]}")
```

### **Option 3: Data Loader Tool**
```bash
python data_loader.py
```
Shows latest signals, top performers, and buy/sell opportunities

---

## 📊 Understanding Your Data

### CSV Columns:
| Column | Meaning |
|--------|---------|
| **close** | Current price |
| **signal** | 1=BUY, 0=HOLD, -1=SELL |
| **sma_20** | 20-day average (short-term trend) |
| **sma_50** | 50-day average (long-term trend) |
| **returns** | % change from previous day |

### How to Read Signals:
```
signal = 1   → Price rising (BUY signal)
signal = 0   → No clear trend (HOLD)
signal = -1  → Price falling (SELL signal)
```

---

## 🎓 Examples

### Get Latest Price & Signal
```python
from data_loader import DataLoader

loader = DataLoader()
signal = loader.get_latest_signal('HDFCBANK')
print(f"{signal['ticker']}: {signal['close']} - {signal['signal_name']}")
```

### Find All BUY Signals
```python
from data_loader import DataLoader

loader = DataLoader()
buy_signals = loader.get_buy_signals('daily')
print(buy_signals)
```

### Performance Metrics
```python
from data_loader import DataLoader

loader = DataLoader()
perf = loader.get_ticker_performance('INFY', 'daily')
print(f"Return: {perf['total_return']:.2f}%")
print(f"Win Rate: {perf['win_rate']:.1f}%")
```

---

## 📚 Documentation

- **`README.md`** - Complete guide
- **`SETUP_GUIDE.md`** - Step-by-step setup
- **`QUICK_REFERENCE.md`** - Command cheat sheet
- **`PROJECT_SUMMARY.txt`** - What was created
- **`INDEX.md`** - Full file index

---

## 🔧 Customization

### Change Moving Averages
Edit `strategy_fetcher.py` → `calculate_signals()` method

### Change Time Period
Edit `config.py` → `DATA_CONFIG['history_years']`

### Change Signal Logic
Implement your own strategy in `calculate_signals()` method

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| "401 Unauthorized" | Run `python get_access_token.py` again |
| No data found | Run `python strategy_fetcher.py` |
| Token invalid | Update `strategy_fetcher.py` with new token |
| Slow connection | Increase delay: `time.sleep(1.0)` |

---

## 📈 Tickers Included

208 major Indian stocks including:
- Banks: HDFCBANK, ICICIBANK, AXISBANK, SBIN, KOTAKBANK
- IT: INFY, TCS, WIPRO, HCLTECH, TECHM
- Energy: RELIANCE, ONGC, BPCL
- Pharma: DRREDDY, SUNPHARMA, CIPLA
- And 170+ more companies

---

## 🎯 What This Does

✅ **Fetches 20-year data** from Upstox API
✅ **Creates 3 timeframes** (daily, weekly, monthly)
✅ **Calculates signals** (buy/sell/hold)
✅ **Exports to CSV** (208+ files)
✅ **Generates reports** (performance, heatmap)
✅ **100% customizable** (your own indicators)

---

## 🔒 Important Notes

- Your access token is saved in `access_token.txt`
- Keep this file PRIVATE (don't share, don't commit to git)
- Add to `.gitignore`:
  ```
  access_token.txt
  strategy_data/
  ```

---

## 🚀 Next Steps

1. **Run the 5-minute setup above**
2. **Review your data in Excel or Python**
3. **Customize signals if desired**
4. **Use for backtesting or live trading**

---

## 📞 Getting Help

1. Check `README.md` for complete documentation
2. Review error message carefully
3. Check `QUICK_REFERENCE.md` for examples
4. Verify access token is valid

---

**Ready? Start with:** 
```bash
pip install -r requirements.txt
python get_access_token.py
```

**Time needed: 5 minutes setup + 30 minutes data download**

---

## 🎓 Files You'll Use Most

1. **`strategy_fetcher.py`** - To download data (run once)
2. **`strategy_analyzer.py`** - To generate reports (run once)
3. **`data_loader.py`** - To analyze data (run anytime)
4. **CSVs in `strategy_data/`** - Your actual trading data

---

**Good luck with your trading strategy! 🚀**
