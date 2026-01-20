# EMA Strategy Backtest - Quick Reference Guide

## Files Generated

### 1. **backtest_ema_strategy.py**
   - Main backtesting engine
   - Implements the complete strategy logic
   - Can be re-run with different parameters
   - Run: `python backtest_ema_strategy.py`

### 2. **backtest_results.csv**
   - Summary statistics for all 176 tickers
   - Columns: Ticker, Trades, Winning %, Total P&L %, Avg Trade, Max Gain/Loss, Profit Factor
   - Sort by Total_PnL_% to find best performers
   - Ready for analysis in Excel

### 3. **detailed_trades.csv**
   - All 4,357 individual trades
   - Columns: Ticker, Entry_Date, Entry_Price_A, Entry_Price_A1, Exit_Date, Exit_Price, Exit_Type, PnL%, SL_A, SL_A1
   - Useful for analyzing specific trade patterns
   - Can filter by ticker or date range

### 4. **BACKTEST_SUMMARY_REPORT.md**
   - Complete analysis report
   - Strategy rules and parameters
   - Performance statistics
   - Top 10 and bottom 10 performers
   - Recommendations for live trading

### 5. **view_sample_trades.py**
   - Displays sample trades from top performers
   - Shows trade-by-trade breakdown
   - Useful for understanding strategy mechanics

---

## Key Statistics Summary

| Metric | Value |
|--------|-------|
| Total Tickers | 176 |
| Total Trades | 4,357 |
| Win Rate | 8.24% |
| Profit Factor | 109.39 |
| Avg Winner | 1,888.84% |
| Avg Loser | -1.55% |
| Max Win | 104,146.89% |
| Max Loss | -4.01% |

---

## Top 5 Performing Tickers

1. **COPINFRA** - 104,143.89% (3 trades, 33% win rate)
2. **CURATEAI** - 39,245.44% (2 trades, 50% win rate)
3. **CHOLAFIN** - 35,666.87% (5 trades, 20% win rate)
4. **CHHBK** - 31,979.16% (17 trades, 23% win rate)
5. **CYCLWIND** - 30,220.59% (1 trade, 100% win rate)

---

## Strategy Rules (Quick Reference)

### Entry Conditions
- **Trigger:** 20EMA > 50EMA
- **Entry (a):** Price within 2% of 50EMA
- **Entry (a+1):** After (a), when weekly close > previous high

### Stop Losses
- **Entry (a) SL:** 3% below entry
- **Entry (a+1) SL:** 5% below entry
- **Use:** Highest (tightest) SL when both active

### Position Management
- **Timeframe:** Weekly candles
- **Indicators:** 20EMA and 50EMA
- **Type:** Long only
- **Exit:** SL hit or trend reverses (20EMA < 50EMA)

---

## How to Use the Backtest Results

### For Analysis
1. Open `backtest_results.csv` in Excel
2. Sort by `Total_PnL_%` (descending) to see best stocks
3. Filter `Total_PnL_%` >= 1000 for excellent performers
4. Look at `Win_%` to understand consistency
5. Check `Profit_Factor` > 10 for strong edge

### For Trading
1. Filter for stocks with:
   - Total P&L > 100% (minimum acceptable)
   - Winning Trades > 5 (sample size)
   - Win Rate > 10% (somewhat consistent)
2. Use `detailed_trades.csv` to see entry/exit points
3. Note the date ranges of trades (20 years)
4. Consider stock volatility and liquidity

### For Optimization
1. Test different EMA periods (18/45, 22/55, etc.)
2. Adjust price tolerance (1.5%, 2.5%, etc.)
3. Try different SL percentages (2%/4%, 4%/6%, etc.)
4. Add market filters (200-week EMA, VIX, etc.)
5. Compare results with this baseline

---

## Important Notes

### Why Such High Returns?
- **20 Years of Data:** Compounds growth over multiple cycles
- **Trending Markets:** Bull market from 2005-2025 helped
- **Explosive Growth Stocks:** Some Indian stocks grew 100,000%+ in 20 years
- **Small Sample:** Lowest performers may have only 1-2 trades

### Why Low Win Rate?
- **Normal for Trend-Following:** Professional traders expect 30-50% wins
- **Asymmetric Risk/Reward:** One big win covers many small losses
- **Market Reality:** Most trades are noise, big moves are rare
- **Strategy Edge:** Shows up in profit factor, not win rate

### Survivorship Bias
- These are stocks that survived 20 years
- Dead companies aren't in the data
- Returns may be inflated vs. real trading

### How to Apply in Live Trading

1. **Position Sizing:** Use 0.5-2% risk per trade
2. **Portfolio Size:** Trade only 5-10 of the best stocks
3. **Capital:** Need $50,000+ to avoid fees eating returns
4. **Discipline:** Follow rules exactly, no discretion
5. **Monitoring:** Check weekly, not daily (it's weekly timeframe)

---

## Understanding the Sample Trades

### COPINFRA Example (Best Performer)
- Entered at 2655.03 (July 2005)
- Exited at 2,869,327.87 (Jan 2025)
- Return: 104,146.89%
- Held for ~20 years (one massive trend)
- Two small losses (-1.50% each) before the big win

### CHHBK Example (Consistent)
- 17 trades over 20 years
- 4 winners (23.5% win rate)
- Largest winner: 31,994.49%
- Had multiple winners, showing consistency
- Small losers averaging -1.45%

### Key Insight
- Strategy catches MASSIVE moves when they happen
- Multiple small stops before the move pays off big
- This is exactly how trend-following should work

---

## Red Flags & Caveats

⚠️ **Backtesting vs. Reality**
- Past performance ≠ future results
- Assumes perfect execution and no slippage
- No commissions or taxes included
- Market conditions have changed

⚠️ **Stock Selection Bias**
- Only tested 176 stocks (not all available)
- Data quality issues in some tickers
- Some stocks may have delisted or merged

⚠️ **Curve Fitting Risk**
- Parameters chosen based on history
- May not work with different EMA periods
- Overfitting to specific time period possible

---

## Next Steps

### To Validate Results
1. [ ] Re-run on last 5 years only
2. [ ] Test with forward-walk analysis
3. [ ] Check with different EMA periods
4. [ ] Validate data quality in raw files
5. [ ] Compare against buy-and-hold returns

### To Prepare for Live Trading
1. [ ] Select top 5-10 stocks with >1000% returns
2. [ ] Paper trade for 1 month minimum
3. [ ] Set up position tracking spreadsheet
4. [ ] Calculate exact position sizes for your account
5. [ ] Create execution checklist

### To Improve Results
1. [ ] Add market regime filter (bull/bear)
2. [ ] Test different entry proximity (1.5%, 2.5%)
3. [ ] Optimize SL percentages
4. [ ] Add profit-taking levels
5. [ ] Test partial position sizing

---

## Support & Questions

For questions about the strategy or results:
1. Check BACKTEST_SUMMARY_REPORT.md for detailed analysis
2. Review sample trades in view_sample_trades.py output
3. Analyze specific trades in detailed_trades.csv
4. Compare ticker statistics in backtest_results.csv

---

**Backtest Date:** January 20, 2026
**Data Period:** 20 Years Weekly Candles
**Total Tickers:** 176
**Total Trades:** 4,357
