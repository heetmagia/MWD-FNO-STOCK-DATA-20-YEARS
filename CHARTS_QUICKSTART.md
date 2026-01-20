# 📊 Candlestick Charts - Quick Start

## What You Get

Interactive candlestick charts showing:
- **Candles** = Price action (Open, High, Low, Close)
- **Blue Line** = EMA(20) - Fast trend
- **Red Line** = EMA(50) - Slow trend  
- **Signals** = Marked with colored triangles and stars
- **Volume** = Bars at bottom

---

## 🚀 Quick Start (2 Steps)

### **Step 1: Install Plotly** (if needed)
```bash
pip install plotly
```

### **Step 2: Generate Charts**
```bash
python candlestick_charts.py
```

✅ Charts will be saved to `strategy_data/charts/` folder as HTML files

---

## 📈 What the Signals Mean

| Symbol | Color | Meaning | Strategy |
|--------|-------|---------|----------|
| ⬆️ **Triangle** | GREEN | BUY - 20EMA > 50EMA | Go LONG |
| ⬇️ **Triangle** | RED | SELL - 20EMA < 50EMA | Exit LONG |
| ⭐ **Star** | GOLD | KEY AREA - Price at 50EMA + Bullish | Best Entry Point |

---

## 💡 How to Read the Charts

### **Perfect Entry Pattern (⭐ Gold Star)**
```
✓ Blue line (EMA20) is ABOVE Red line (EMA50)
✓ Price is touching or near Red line (EMA50)
✓ Gold star appears on the chart
→ BUY SIGNAL with excellent risk/reward
```

### **When to Exit (🔴 Red Triangle)**
```
✓ Blue line (EMA20) crosses BELOW Red line (EMA50)
✓ Red triangle appears
→ SELL SIGNAL - Trend has reversed
```

---

## 📂 Output

After running the script, you'll find:

```
strategy_data/charts/
├── HDFCBANK_monthly_chart.html    ← Open in browser
├── INFY_monthly_chart.html
├── TCS_monthly_chart.html
├── RELIANCE_monthly_chart.html
└── ... (more tickers)
```

**Just open any HTML file in your web browser!**

---

## 🎮 Interactive Features

Click on the charts to:
- **Zoom**: Click and drag
- **Pan**: Shift + drag
- **Hover**: See exact values
- **Toggle**: Click legend to show/hide lines
- **Reset**: Double-click to zoom out

---

## 📊 Example Interpretation

### Chart showing HDFCBANK Monthly

```
              ⭐ (GOLD STAR HERE)
              │ Price touching EMA50
              ↓
    ┌─────────┴─────────┐
    │   Blue (EMA20)    │  ← Above Red line = BULLISH
    │      ▲            │
    │     ╱ ╲           │
    │    ╱   ╲──────┐   │
    └───────────────┼───┘
        Red (EMA50) │
                    ↓
              (Support Level)

Conclusion: EXCELLENT BUY SETUP!
- Trend is up (Blue > Red)
- Price pulled back to support (EMA50)
- Ready to bounce up again
```

---

## 🎯 Trading Decision Flow

```
1. Open Monthly Chart
   ↓
2. Is there a GOLD STAR (⭐)?
   ├─ YES → Consider entry
   └─ NO → Wait for setup
   ↓
3. Check if BLUE > RED
   ├─ YES → Bullish confirmed
   └─ NO → Wait for crossover
   ↓
4. Check VOLUME
   ├─ HIGH → Strong signal
   └─ LOW → Weak signal
   ↓
5. DECISION → Buy or Wait
```

---

## 📋 Tickers Included

By default, charts are generated for:
- HDFCBANK (Banking)
- INFY (IT)
- TCS (IT)
- RELIANCE (Energy)
- SBIN (Banking)
- WIPRO (IT)
- ITC (FMCG)
- MARUTI (Auto)
- AXISBANK (Banking)
- DRREDDY (Pharma)

---

## 🔄 How to Customize

### Add More Tickers

Edit `candlestick_charts.py`, find:
```python
sample_tickers = [
    'HDFCBANK',
    'INFY',
    # Add your tickers here:
    'TATASTEEL',
    'SUNPHARMA',
]
```

### View Different Time Periods

```python
# For 2 years of monthly data
generator.create_comparison_charts(sample_tickers, 'monthly', last_n_periods=24)

# For 1 year of weekly data
generator.create_candlestick_chart('HDFCBANK', 'weekly', last_n_periods=52)

# For 6 months of daily data
generator.create_candlestick_chart('INFY', 'daily', last_n_periods=125)
```

---

## 🎓 Key Concepts

### **EMA (Exponential Moving Average)**
- Gives more weight to recent prices
- Responds faster than SMA
- Blue (EMA20) = Short-term
- Red (EMA50) = Long-term

### **Golden Cross**
- Blue crosses ABOVE Red
- Strong bullish signal
- Trend reversal likely

### **Death Cross**
- Blue crosses BELOW Red
- Strong bearish signal
- Downtrend likely starts

### **Support Level**
- EMA50 acts as support
- When price touches it with Blue > Red
- Likely to bounce up

---

## 📈 Real Example

**HDFCBANK Monthly Chart Analysis:**

```
MONTH    │ PRICE │ EMA20 │ EMA50 │ SIGNAL │ VOLUME
─────────┼───────┼───────┼───────┼────────┼────────
Jan 2026 │ 1850  │ 1840  │ 1820  │ 🟢 BUY │ High
Dec 2025 │ 1840  │ 1835  │ 1825  │ 🟢 BUY │ High
Nov 2025 │ 1800  │ 1830  │ 1835  │ ⭐ KEY │ Medium
Oct 2025 │ 1790  │ 1825  │ 1840  │ 🔴 SELL│ Low

Interpretation:
- October: Bearish (Red > Blue)
- November: GREAT BUY! (Price at EMA50 + Blue > Red)
- December-Jan: Uptrend continues
```

---

## ⚠️ Important Notes

✅ **Use Multiple Timeframes**: Monthly + Weekly + Daily
✅ **Confirm with Volume**: High volume = Stronger signal
✅ **Wait for Pattern Completion**: Don't enter on half-formed signals
✅ **Use Stop Loss**: Place below EMA50
✅ **Monitor for Reversal**: Watch for red triangles

---

## 🆘 Troubleshooting

| Issue | Solution |
|-------|----------|
| No charts appear | Run `python strategy_fetcher.py` first |
| Charts are blank | Ensure CSV files have data |
| Charts won't open | Use Chrome/Firefox/Edge browser |
| Missing EMA lines | Regenerate with updated script |

---

## 📞 Next Steps

1. ✅ Install plotly: `pip install plotly`
2. ✅ Generate charts: `python candlestick_charts.py`
3. ✅ Open HTML files in browser
4. ✅ Identify gold stars (⭐) patterns
5. ✅ Use signals for trading decisions

---

**Status**: ✅ Ready to Use
**Charts**: Interactive & Responsive
**Time to Generate**: 1-2 minutes
**Browser Compatible**: Chrome, Firefox, Edge

Good luck! 🚀


