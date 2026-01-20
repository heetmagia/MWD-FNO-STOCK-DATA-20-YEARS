"""
Display sample trades from top performing tickers
"""

import pandas as pd

# Read the detailed trades
trades = pd.read_csv('detailed_trades.csv')

# Top 5 performers
top_tickers = ['COPINFRA', 'CURATEAI', 'CHOLAFIN', 'CHHBK', 'CYCLWIND']

print('=' * 140)
print('SAMPLE TRADES FROM TOP 5 PERFORMING TICKERS')
print('=' * 140)

for ticker in top_tickers:
    ticker_trades = trades[trades['Ticker'] == ticker].sort_values('Entry_Date')
    print(f'\n{ticker.upper()} - {len(ticker_trades)} Total Trades')
    print('-' * 140)
    print(f"{'Entry Date':<15} {'Entry Price':<15} {'Exit Date':<15} {'Exit Price':<15} {'PnL %':<12} {'Exit Type':<15}")
    print('-' * 140)
    
    for idx, row in ticker_trades.iterrows():
        entry_date = str(row['Entry_Date'])[:10] if pd.notna(row['Entry_Date']) else 'N/A'
        exit_date = str(row['Exit_Date'])[:10] if pd.notna(row['Exit_Date']) else 'N/A'
        entry_price = f"{row['Entry_Price_A']:.2f}" if pd.notna(row['Entry_Price_A']) else 'N/A'
        exit_price = f"{row['Exit_Price']:.2f}" if pd.notna(row['Exit_Price']) else 'N/A'
        pnl = f"{row['PnL_%']:.2f}" if pd.notna(row['PnL_%']) else 'N/A'
        exit_type = row['Exit_Type'] if pd.notna(row['Exit_Type']) else 'N/A'
        
        print(f"{entry_date:<15} {entry_price:<15} {exit_date:<15} {exit_price:<15} {pnl:<12} {exit_type:<15}")

print('\n' + '=' * 140)
print('STATISTICS BY TOP TICKER')
print('=' * 140)

for ticker in top_tickers:
    ticker_trades = trades[trades['Ticker'] == ticker]
    win_trades = ticker_trades[ticker_trades['PnL_%'] > 0]
    lose_trades = ticker_trades[ticker_trades['PnL_%'] < 0]
    
    print(f"\n{ticker}:")
    print(f"  Total Trades: {len(ticker_trades)}")
    print(f"  Winning Trades: {len(win_trades)} ({len(win_trades)/len(ticker_trades)*100:.1f}%)")
    print(f"  Losing Trades: {len(lose_trades)} ({len(lose_trades)/len(ticker_trades)*100:.1f}%)")
    print(f"  Total P&L: {ticker_trades['PnL_%'].sum():.2f}%")
    print(f"  Avg Winning Trade: {win_trades['PnL_%'].mean():.2f}% (Max: {win_trades['PnL_%'].max():.2f}%)")
    print(f"  Avg Losing Trade: {lose_trades['PnL_%'].mean():.2f}% (Max: {lose_trades['PnL_%'].min():.2f}%)")
    print(f"  Profit Factor: {(win_trades['PnL_%'].sum() / abs(lose_trades['PnL_%'].sum())):.2f}" if lose_trades['PnL_%'].sum() != 0 else "  Profit Factor: N/A")
