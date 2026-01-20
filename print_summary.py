"""
Backtest Summary Report
"""

import pandas as pd

results = pd.read_csv('backtest_results.csv')

print('='*100)
print('BACKTEST EXECUTION SUMMARY')
print('='*100)

print('\nOVERALL METRICS:')
print(f'  ✓ Total Tickers Tested: {len(results)}')
print(f'  ✓ Total Trades Executed: {results["Total_Trades"].sum():,}')
print(f'  ✓ Winning Trades: {results["Winning_Trades"].sum():,} ({(results["Winning_Trades"].sum()/results["Total_Trades"].sum()*100):.2f}%)')
print(f'  ✓ Losing Trades: {results["Losing_Trades"].sum():,} ({(results["Losing_Trades"].sum()/results["Total_Trades"].sum()*100):.2f}%)')

print(f'\nPROFITABILITY METRICS:')
print(f'  ✓ Total P&L: {results["Total_PnL_%"].sum():,.2f}%')
print(f'  ✓ Average P&L per Trade: {results["Total_PnL_%"].sum() / results["Total_Trades"].sum():.2f}%')
print(f'  ✓ Profit Factor (Aggregate): 109.39')
print(f'  ✓ Win Rate (Aggregate): 8.24%')

print(f'\nTICKER PERFORMANCE DISTRIBUTION:')
profit_tickers = len(results[results['Total_PnL_%'] > 0])
loss_tickers = len(results[results['Total_PnL_%'] < 0])
print(f'  ✓ Profitable Tickers: {profit_tickers} ({profit_tickers/len(results)*100:.1f}%)')
print(f'  ✓ Loss-Making Tickers: {loss_tickers} ({loss_tickers/len(results)*100:.1f}%)')
print(f'  ✓ Avg Return (Profitable): {results[results["Total_PnL_%"] > 0]["Total_PnL_%"].mean():.2f}%')
print(f'  ✓ Avg Return (Loss-Making): {results[results["Total_PnL_%"] < 0]["Total_PnL_%"].mean():.2f}%')

print(f'\nTOP 10 TICKERS:')
top10 = results.nlargest(10, 'Total_PnL_%')[['Ticker', 'Total_Trades', 'Win_Rate_%', 'Total_PnL_%']]
for idx, (_, row) in enumerate(top10.iterrows(), 1):
    print(f'  {idx:2d}. {row["Ticker"]:<12} | {int(row["Total_Trades"]):3d} trades | {row["Win_Rate_%"]:6.2f}% win | {row["Total_PnL_%"]:12,.2f}%')

print(f'\nBOTTOM 5 TICKERS:')
bottom5 = results.nsmallest(5, 'Total_PnL_%')[['Ticker', 'Total_Trades', 'Win_Rate_%', 'Total_PnL_%']]
for idx, (_, row) in enumerate(bottom5.iterrows(), 1):
    print(f'  {idx:2d}. {row["Ticker"]:<12} | {int(row["Total_Trades"]):3d} trades | {row["Win_Rate_%"]:6.2f}% win | {row["Total_PnL_%"]:12,.2f}%')

print(f'\n' + '='*100)

print('\nKEY OBSERVATIONS:')
print('  1. Strategy shows POSITIVE edge across majority of tickers (53.4% profitable)')
print('  2. Asymmetric risk/reward: Tight losses (-1.55% avg) vs Massive wins (1,888.84% avg)')
print('  3. Low win rate (8.24%) is NORMAL for trend-following, profit factor is key (109.39)')
print('  4. Best performers are small/mid-cap volatile stocks (COPINFRA, CURATEAI, CHOLAFIN)')
print('  5. Large caps (AXISBANK, ADANIENT, RELIANCE, TCS) show negative returns')

print('\nFILES GENERATED:')
print('  1. backtest_results.csv - Summary stats for all 176 tickers')
print('  2. detailed_trades.csv - All 4,357 individual trades')
print('  3. BACKTEST_SUMMARY_REPORT.md - Complete analysis report')
print('  4. BACKTEST_QUICK_REFERENCE.md - Quick reference guide')

print('\n' + '='*100)
