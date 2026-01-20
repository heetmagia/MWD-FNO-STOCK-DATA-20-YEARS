# 📊 Candlestick Charts with EMA Signals Guide

## What This Script Does

Generates **interactive candlestick charts** showing:
- Price action (OHLC candlesticks)
- EMA(20) - Blue line (fast trend)
- EMA(50) - Red line (slow trend)
- Trading signals visualized as markers
- Volume bars below

---

## Signal Markers on Charts

### 🟢 **GREEN TRIANGLE UP** = BUY Signal
- **Condition**: 20EMA > 50EMA
- **Meaning**: Bullish trend is active
- **Action**: Consider entering long positions

### 🔴 **RED TRIANGLE DOWN** = SELL Signal
- **Condition**: 20EMA < 50EMA
- **Meaning**: Bearish trend is active
- **Action**: Consider exiting long positions

### ⭐ **GOLD STAR** = KEY AREA
- **Condition**: Price at/near 50EMA AND 20EMA > 50EMA
- **Meaning**: Price touching support at 50EMA with bullish trend
- **Action**: Excellent entry point with good risk/reward ratio

---

## How to Use

### **Step 1: Install Plotly** (if not already installed)
```bash
pip install plotly
```

### **Step 2: Ensure Data Exists**
Make sure you've run:
```bash
python strategy_fetcher.py
```
This creates the `strategy_data/` folder with CSV files.

### **Step 3: Generate Charts**
```bash
python candlestick_charts.py
```

### **Step 4: View Charts**
Charts are saved in `strategy_data/charts/` as HTML files:
- Open any HTML file in your web browser
- They are interactive (zoom, pan, hover for details)

---

## Chart Features

### **Interactive Elements**
- **Zoom**: Click and drag to zoom into specific time periods
- **Pan**: Shift+drag to move left/right
- **Hover**: Move mouse over candles to see exact values
- **Toggle Legend**: Click legend items to show/hide lines
- **Reset**: Double-click to reset zoom

### **Displayed Information**
- Date on X-axis
- Price (₹) on Y-axis
- Volume at bottom
- All three EMAs visible

---

## Understanding the Charts

### Example: Bullish Setup
```
When you see:
  • Blue line (EMA20) above Red line (EMA50)
  • Price near Red line (EMA50)
  • Gold star appears
  
This is the BEST entry point! 
The trend is up, price pulled back to support, ready to rally again.
```

### Example: Bearish Setup
```
When you see:
  • Red line (EMA50) above Blue line (EMA20)
  • Price falling below both EMAs
  • Red triangle appears
  
Exit position! Downtrend is active.
```

---

## Sample Tickers in Charts

Default tickers included:
1. HDFCBANK - Banking sector
2. INFY - IT sector
3. TCS - IT sector
4. RELIANCE - Energy/Diversified
5. SBIN - Banking sector
6. WIPRO - IT sector
7. ITC - FMCG sector
8. MARUTI - Auto sector
9. AXISBANK - Banking sector
10. DRREDDY - Pharma sector

---

## Customizing Charts

### To Add More Tickers
Edit `candlestick_charts.py`, line ~200:

```python
sample_tickers = [
    'HDFCBANK',
    'INFY',
    'TCS',
    # Add your tickers here:
    'ADANIGREEN',
    'TATASTEEL',
    'SUNPHARMA',
]
```

### To Change Time Period
Edit the `last_n_periods` parameter:

```python
# For monthly charts: 60 = 5 years, 120 = 10 years
generator.create_comparison_charts(sample_tickers, 'monthly', last_n_periods=120)

# For weekly charts: 100 = ~2 years, 260 = ~5 years
generator.create_candlestick_chart('HDFCBANK', 'weekly', last_n_periods=260)

# For daily charts: 250 = ~1 year, 1260 = ~5 years
generator.create_candlestick_chart('INFY', 'daily', last_n_periods=1260)
```

### To Change Timeframe
Available options:
- `'daily'` - Each day
- `'weekly'` - Each week
- `'monthly'` - Each month

---

## What Each Component Tells You

### **Candlesticks**
- **Green candle** = Close > Open (bullish day)
- **Red candle** = Close < Open (bearish day)
- **Tall candle** = High volatility
- **Small candle** = Low volatility

### **Blue Line (EMA20)**
- Follows price closely
- Represents short-term trend
- Faster to respond to changes

### **Red Line (EMA50)**
- Smoother, more stable
- Represents long-term trend
- Acts as support/resistance

### **Volume Bars**
- **Tall bar** = Strong trading activity
- **Short bar** = Weak trading activity
- **Green bar volume** = Buying pressure
- **Red bar volume** = Selling pressure

---

## Trading Strategy Based on Charts

### **Entry Points (LONG)**
1. Look for **gold stars (⭐)** on monthly charts
2. Confirm **EMA20 > EMA50**
3. Check **volume** is increasing
4. Entry price should be **near/at EMA50**

### **Exit Points**
1. **Stop Loss**: Below EMA50 with volume
2. **Take Profit**: At resistance levels (previous highs)
3. **Trailing Stop**: Keep 2-3% below EMA20

### **Avoid Trading**
1. When both EMAs are flat (consolidation)
2. Low volume environment
3. Around earnings dates

---

## File Locations

After running the script:

```
strategy_data/
├── charts/
│   ├── HDFCBANK_monthly_chart.html
│   ├── INFY_monthly_chart.html
│   ├── TCS_monthly_chart.html
│   ├── ... (more tickers)
│   ├── HDFCBANK_weekly_chart.html
│   └── INFY_daily_chart.html
└── (CSV files)
```

---

## Quick Start Commands

```bash
# View all available tickers in data
ls strategy_data/*.csv

# Generate all charts
python candlestick_charts.py

# View specific chart
start strategy_data/charts/HDFCBANK_monthly_chart.html  # Windows
open strategy_data/charts/HDFCBANK_monthly_chart.html   # macOS
```

---

## Reading Multiple Timeframes

### **Best Practice**: View all three timeframes
1. **Monthly** - Identify major trends
2. **Weekly** - Find support/resistance levels
3. **Daily** - Time precise entry

Example for HDFCBANK:
- Monthly: Is trend bullish? (20EMA > 50EMA)
- Weekly: Is 50EMA acting as support?
- Daily: Is there a gold star pattern?

---

## Tips for Success

✅ **Use Monthly Charts** for long-term trend identification
✅ **Check Gold Stars** as primary entry points
✅ **Confirm with Volume** - Higher volume = Stronger signal
✅ **Wait for EMA Alignment** - Both EMAs pointing same direction
✅ **Risk/Reward** - Entry at 50EMA gives good stop loss placement
✅ **Multi-timeframe** - Align daily with weekly with monthly

---

## Troubleshooting

### No charts generated?
```bash
# Check if data exists
ls strategy_data/*.csv

# If empty, run data fetcher first
python strategy_fetcher.py
```

### Charts look empty?
- Verify CSV files have data
- Check date range in charts
- Ensure 'ema_20' and 'ema_50' columns exist in CSV

### HTML file won't open?
- Use a modern browser (Chrome, Firefox, Edge)
- Don't move HTML files outside their folder
- Re-generate charts if moved

---

## Next Steps

1. **Generate charts**: `python candlestick_charts.py`
2. **Open a HTML file** in your browser
3. **Identify key areas** (gold stars)
4. **Validate signals** across multiple timeframes
5. **Track ticker performance** over time

---

**Created**: January 2026
**Requires**: plotly, pandas
**Status**: Ready to use ✓
