# 📊 Trading Charts & Signals - Complete Package

## What You Now Have

Three complementary tools to visualize and understand ticker behavior:

### 1. **`candlestick_charts.py`** - Interactive Visual Charts
   - Candlestick charts with OHLC data
   - EMA(20) and EMA(50) overlays
   - Trading signals marked with triangles and stars
   - Volume bars
   - Interactive zoom/pan/hover

### 2. **`signal_summary_report.py`** - Text-based Signal Summary
   - List all current signals for all tickers
   - Group by signal type (Key Areas, Buy, Hold, Sell)
   - Performance metrics
   - Trend analysis
   - Top opportunities

### 3. **EMA-based Signal Strategy** - Modified in `strategy_fetcher.py`
   - EMA(20) and EMA(50) instead of SMA
   - 4 signal types:
     - Signal = 2: 🎯 KEY AREA (Price at 50EMA + 20EMA > 50EMA)
     - Signal = 1: 🟢 BUY (20EMA > 50EMA)
     - Signal = 0: ⏸️ HOLD (No clear signal)
     - Signal = -1: 🔴 SELL (20EMA < 50EMA)

---

## 🚀 How to Use

### **Step 1: Generate Data** (if not done already)
```bash
python strategy_fetcher.py
```
This creates CSV files with all OHLC data and EMA calculations.

### **Step 2: Generate Summary Report**
```bash
python signal_summary_report.py
```
Shows text-based summary of all signals in console.

### **Step 3: Generate Interactive Charts**
```bash
# Install plotly first
pip install plotly

# Generate charts
python candlestick_charts.py
```
Creates HTML charts in `strategy_data/charts/` folder.

### **Step 4: View Charts**
- Open `strategy_data/charts/TICKER_timeframe_chart.html` in browser
- Explore interactive candlesticks with EMAs and signals

---

## 📈 Output Files

### After running `strategy_fetcher.py`:
```
strategy_data/
├── HDFCBANK_daily.csv       (20 years daily data)
├── HDFCBANK_weekly.csv      (20 years weekly data)
├── HDFCBANK_monthly.csv     (20 years monthly data)
├── (repeat for all 208 tickers)
└── summary.csv              (overview)
```

Each CSV contains:
- date, open, high, low, close, volume
- **ema_20** (new!)
- **ema_50** (new!)
- **signal** (new signal types!)
- price_to_ema50_pct, ema20_ema50_diff, returns

### After running `signal_summary_report.py`:
Console output showing:
- All signals grouped by type
- Top 5 key areas
- Statistics

### After running `candlestick_charts.py`:
```
strategy_data/charts/
├── HDFCBANK_monthly_chart.html     (interactive)
├── HDFCBANK_weekly_chart.html
├── HDFCBANK_daily_chart.html
├── INFY_monthly_chart.html
├── ... (and more)
```

---

## 🎯 Understanding Signals

### **Signal = 2: 🎯 KEY AREA**
**What it means**: Price is touching/near 50EMA (support) while 20EMA is above 50EMA (bullish)
**Conditions**:
- Price within ±2% of 50EMA
- 20EMA > 50EMA
**Trading Action**: Excellent entry point for longs
**Risk/Reward**: Low risk (stop below 50EMA), high reward (trend continuation)

### **Signal = 1: 🟢 BUY**
**What it means**: Bullish trend is active
**Conditions**:
- 20EMA > 50EMA
**Trading Action**: Stay long or enter new positions
**Momentum**: Trend is strong

### **Signal = 0: ⏸️ HOLD**
**What it means**: No clear trend direction
**Conditions**:
- 20EMA ≈ 50EMA (flat)
**Trading Action**: Wait for clearer signals
**Caution**: Consolidation/indecision

### **Signal = -1: 🔴 SELL**
**What it means**: Bearish trend is active
**Conditions**:
- 20EMA < 50EMA
**Trading Action**: Exit long positions
**Caution**: Downtrend active

---

## 💡 How to Read the Charts

### **Chart Components**:
```
┌─────────────────────────────────────────────────────────────┐
│ Candlestick Chart with EMA Signals                          │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ▲ Price                          ⭐ (Gold Star = Key Area) │
│  │                     /‾‾\                                  │
│  │    20EMA (Blue)    /    \      🟢 (Green Triangle = Buy) │
│  │      ↗️ ↗️        /      \     │                          │
│  │     ╱  ╲         ╱        \    │                          │
│  │    ╱    ╲───────╱          \───│───                      │
│  │ 50EMA (Red) ↓ Support Level    │                          │
│  │                                │                          │
│  └─────────────────────────────────────────────────────────┘
│
│  📊 Volume (Green = Up, Red = Down)                         │
│  ─────────────────────────────────────────────              │
│
Interpretation: BULLISH with support bounce!
```

### **Reading EMA Crossovers**:
```
GOLDEN CROSS:          DEATH CROSS:
Blue crosses ABOVE     Blue crosses BELOW
Red → BUY              Red → SELL

     Blue                    Blue
      ╱╲                      ╲
     ╱  ╲─────                ╲╱─────
    ╱    Red                   ╱ Red
   ╱
BUY SIGNAL            SELL SIGNAL
```

---

## 📊 Practical Example: HDFCBANK

### Scenario 1: Key Area Found (Signal = 2)
```
Chart shows:
- Gold star on last candle
- Price: ₹1,840 (at 50EMA)
- EMA20: ₹1,841 (blue line)
- EMA50: ₹1,840 (red line)
- Blue is ABOVE red
- Volume: High

Action: STRONG BUY SIGNAL
- Entry: ₹1,840
- Stop Loss: ₹1,820 (below EMA50)
- Target: ₹1,900+ (resistance)
- Risk/Reward: 1:3 (20 points risk, 60 points reward)
```

### Scenario 2: Bullish Trend (Signal = 1)
```
Chart shows:
- Green triangle on candle
- Price: ₹1,870
- EMA20: ₹1,865 (blue line above)
- EMA50: ₹1,850 (red line below)
- Trend: Upward

Action: BUY/HOLD SIGNAL
- Trend is strong
- Wait for pullback to EMA50 for better entry
- Or add to existing position
```

### Scenario 3: Bearish Trend (Signal = -1)
```
Chart shows:
- Red triangle on candle
- Price: ₹1,780
- EMA20: ₹1,775 (blue line below)
- EMA50: ₹1,790 (red line above)
- Trend: Downward

Action: SELL/EXIT SIGNAL
- Exit long positions immediately
- Avoid new entries
- Consider shorts if comfortable
```

---

## 🎯 Trading Strategy Using These Tools

### **Multi-Timeframe Confirmation**:
```
1. Check MONTHLY chart
   └─ Identify main trend (blue vs red)
   └─ Look for gold stars (key areas)

2. Check WEEKLY chart
   └─ Confirm direction with main trend
   └─ Find support/resistance
   └─ Look for entry zones

3. Check DAILY chart
   └─ Time precise entry
   └─ Identify intraday signals
   └─ Monitor momentum

4. Decision
   └─ ALL three aligned = HIGH CONFIDENCE TRADE
```

### **Entry Strategy**:
1. **Find Gold Star on Monthly** (Signal = 2)
2. **Confirm Blue > Red on All Timeframes**
3. **Check Volume** is high
4. **Enter at or near 50EMA**
5. **Place Stop** below 50EMA (2-3%)
6. **Target** at resistance (previous high or EMA20 + 20 points)

### **Exit Strategy**:
1. **Profit Targets**: 
   - Take 50% at +5%
   - Take 25% at +10%
   - Trailing stop on remaining

2. **Stop Loss**:
   - Hard stop: 2-3% below entry
   - Or: Below EMA50 with volume

3. **Signal Reversal**:
   - Red triangle appears (Signal = -1)
   - Exit immediately

---

## 📋 Commands Quick Reference

```bash
# Generate data with EMA signals
python strategy_fetcher.py

# Print signal summary report
python signal_summary_report.py

# Generate interactive charts
python candlestick_charts.py

# View specific chart in browser
# Windows:
start strategy_data/charts/HDFCBANK_monthly_chart.html

# macOS:
open strategy_data/charts/HDFCBANK_monthly_chart.html

# Linux:
firefox strategy_data/charts/HDFCBANK_monthly_chart.html
```

---

## 📊 What Each Tool Shows

| Tool | Output | Best For |
|------|--------|----------|
| `strategy_fetcher.py` | CSV files with data | Raw data, backtesting |
| `signal_summary_report.py` | Text summary | Quick overview, which tickers to watch |
| `candlestick_charts.py` | Interactive HTML charts | Visual analysis, pattern recognition |

---

## 🎓 Key Takeaways

✅ **EMA(20) > EMA(50)** = Bullish trend
✅ **Gold Star (⭐)** = Best entry (price at EMA50 + bullish)
✅ **Green Triangle** = Buy zone active
✅ **Red Triangle** = Sell/Exit zone
✅ **High Volume** = Signal confirmation
✅ **Multi-timeframe** = Higher accuracy

---

## 🚀 Next Steps

1. Run: `python strategy_fetcher.py` (if not done)
2. Run: `python signal_summary_report.py` (see all signals)
3. Run: `python candlestick_charts.py` (generate charts)
4. Open charts in browser
5. Identify gold stars and key areas
6. Plan entries and exits
7. Track performance

---

**Status**: ✅ Ready to Use
**Charts**: Interactive (Plotly)
**Signals**: EMA-based with 4 types
**Timeframes**: Daily, Weekly, Monthly
**Tickers**: 208 available

Good luck with your trading! 🎯
