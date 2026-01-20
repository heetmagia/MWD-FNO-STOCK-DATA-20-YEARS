"""
EMA-Based Trading Strategy Backtest
Strategy: Long only using 20EMA and 50EMA on weekly data
Entry: 2-part entry when price is near 50EMA and 20EMA > 50EMA
Stop Loss: 3% for first entry, 5% for second entry
"""

import pandas as pd
import numpy as np
import os
import sys
from datetime import datetime, timedelta
from typing import Dict, List, Tuple
import warnings
warnings.filterwarnings('ignore')

class WeeklyDataProcessor:
    """Convert daily data to weekly data"""
    
    @staticmethod
    def convert_to_weekly(df: pd.DataFrame) -> pd.DataFrame:
        """
        Convert daily OHLCV data to weekly OHLCV
        Uses Thursday as week end (or last trading day of week if Thursday not available)
        """
        df = df.copy()
        df['date'] = pd.to_datetime(df['date'])
        df.set_index('date', inplace=True)
        
        # Resample to weekly - W means week ending on Sunday
        # We'll use business week ending on Friday
        weekly = df.resample('W-FRI').agg({
            'open': 'first',
            'high': 'max',
            'low': 'min',
            'close': 'last',
            'volume': 'sum'
        }).dropna()
        
        weekly = weekly.reset_index()
        weekly['date'] = weekly['date'].dt.date
        
        return weekly

class EMAIndicators:
    """Calculate EMA and related indicators"""
    
    @staticmethod
    def calculate_ema(data: np.ndarray, period: int) -> np.ndarray:
        """Calculate Exponential Moving Average"""
        ema = np.zeros_like(data)
        ema[0] = data[0]
        multiplier = 2 / (period + 1)
        
        for i in range(1, len(data)):
            ema[i] = data[i] * multiplier + ema[i-1] * (1 - multiplier)
        
        return ema
    
    @staticmethod
    def add_ema_to_dataframe(df: pd.DataFrame, periods: List[int] = [20, 50]) -> pd.DataFrame:
        """Add EMA columns to dataframe"""
        df = df.copy()
        
        for period in periods:
            ema_values = EMAIndicators.calculate_ema(df['close'].values, period)
            df[f'ema_{period}'] = ema_values
        
        return df

class TradeTracker:
    """Track individual trades and positions"""
    
    def __init__(self):
        self.trades = []
        self.current_position = None
        self.entry_count = 0
    
    def open_position_part_a(self, date, price, entry_num=1):
        """Open first entry (a) at 50EMA"""
        self.current_position = {
            'entry_date': date,
            'entry_price_a': price,
            'entry_price_a1': None,
            'exit_price': None,
            'exit_date': None,
            'exit_type': None,
            'pnl': 0,
            'pnl_pct': 0,
            'status': 'open_a',
            'sl_a': price * 0.97,  # 3% below entry
            'sl_a1': None,
            'entry_num': entry_num
        }
        self.entry_count = 1
    
    def add_position_part_a1(self, date, price):
        """Add second entry (a+1) after a if weekly close > prev high"""
        if self.current_position and self.current_position['status'] == 'open_a':
            self.current_position['entry_price_a1'] = price
            self.current_position['status'] = 'open_a_a1'
            self.current_position['sl_a1'] = price * 0.95  # 5% below entry
            self.entry_count = 2
    
    def close_position(self, date, price, exit_type='sl'):
        """Close the position"""
        if self.current_position and self.current_position['status'] != 'closed':
            # Calculate PnL based on entries
            if self.entry_count == 1:
                avg_entry = self.current_position['entry_price_a']
                position_size = 1
            else:
                # Average of two entries
                avg_entry = (self.current_position['entry_price_a'] + 
                           self.current_position['entry_price_a1']) / 2
                position_size = 2
            
            self.current_position['exit_price'] = price
            self.current_position['exit_date'] = date
            self.current_position['exit_type'] = exit_type
            self.current_position['status'] = 'closed'
            self.current_position['pnl'] = (price - avg_entry) * position_size
            self.current_position['pnl_pct'] = ((price - avg_entry) / avg_entry * 100) * (position_size / 2)
            
            self.trades.append(self.current_position.copy())
            self.current_position = None
            self.entry_count = 0
    
    def has_open_position(self):
        """Check if there's an open position"""
        return self.current_position is not None


class EMABacktester:
    """Main backtesting engine"""
    
    def __init__(self, data_folder: str = "data"):
        self.data_folder = data_folder
        self.results = {}
        self.weekly_processor = WeeklyDataProcessor()
        self.ema_calculator = EMAIndicators()
    
    def load_and_prepare_data(self, ticker: str) -> pd.DataFrame:
        """Load daily data and convert to weekly"""
        filepath = os.path.join(self.data_folder, f"{ticker}_daily.csv")
        
        try:
            df = pd.read_csv(filepath)
            df['date'] = pd.to_datetime(df['date'])
            df = df.sort_values('date').reset_index(drop=True)
            
            # Convert to weekly
            weekly_df = self.weekly_processor.convert_to_weekly(df)
            
            # Add EMAs
            weekly_df = self.ema_calculator.add_ema_to_dataframe(weekly_df, [20, 50])
            
            return weekly_df
        except Exception as e:
            print(f"Error loading {ticker}: {e}")
            return None
    
    def is_price_near_50ema(self, price: float, ema_50: float, tolerance: float = 0.02) -> bool:
        """Check if price is within 2% of 50EMA (above or below)"""
        lower_bound = ema_50 * (1 - tolerance)
        upper_bound = ema_50 * (1 + tolerance)
        return lower_bound <= price <= upper_bound
    
    def backtest_ticker(self, ticker: str) -> Dict:
        """Run backtest for a single ticker"""
        df = self.load_and_prepare_data(ticker)
        
        if df is None or len(df) < 100:
            return {'ticker': ticker, 'error': 'Insufficient data'}
        
        tracker = TradeTracker()
        
        for i in range(2, len(df)):
            current_row = df.iloc[i]
            prev_row = df.iloc[i-1]
            prev_prev_row = df.iloc[i-2]
            
            curr_date = current_row['date']
            curr_price = current_row['close']
            curr_ema20 = current_row['ema_20']
            curr_ema50 = current_row['ema_50']
            curr_high = current_row['high']
            curr_low = current_row['low']
            prev_high = prev_row['high']
            
            # Check trigger: 20EMA > 50EMA
            trigger_active = curr_ema20 > curr_ema50
            
            # === STOP LOSS CHECK FOR OPEN POSITIONS ===
            if tracker.has_open_position():
                position = tracker.current_position
                
                # Check stop loss hits
                sl_hit = False
                if position['status'] == 'open_a':
                    # SL for entry (a) is 3% below entry
                    if curr_low <= position['sl_a']:
                        tracker.close_position(curr_date, position['sl_a'], 'sl_a')
                        sl_hit = True
                
                elif position['status'] == 'open_a_a1':
                    # For two entries, check which SL was hit first
                    # Use the tightest (highest) SL
                    effective_sl = max(position['sl_a'], position['sl_a1'])
                    if curr_low <= effective_sl:
                        tracker.close_position(curr_date, effective_sl, 'sl')
                        sl_hit = True
                
                if not sl_hit and trigger_active:
                    # Continue with open position - look for second entry or maintain
                    if position['status'] == 'open_a':
                        # Check for second entry: weekly close > previous week high
                        if curr_price > prev_high:
                            tracker.add_position_part_a1(curr_date, curr_price)
            
            # === NEW POSITION ENTRY LOGIC ===
            if not tracker.has_open_position() and trigger_active:
                # Entry (a): Price hits 50EMA (within 2%)
                if self.is_price_near_50ema(curr_price, curr_ema50, tolerance=0.02):
                    tracker.open_position_part_a(curr_date, curr_price)
        
        # Close any remaining open position at last price
        if tracker.has_open_position():
            last_row = df.iloc[-1]
            tracker.close_position(last_row['date'], last_row['close'], 'end_of_data')
        
        # Calculate statistics
        stats = self._calculate_stats(ticker, tracker.trades, df)
        return stats
    
    def _calculate_stats(self, ticker: str, trades: List[Dict], df: pd.DataFrame) -> Dict:
        """Calculate comprehensive statistics for a ticker"""
        stats = {
            'ticker': ticker,
            'total_trades': len(trades),
            'winning_trades': 0,
            'losing_trades': 0,
            'total_pnl': 0,
            'total_pnl_pct': 0,
            'win_rate': 0,
            'avg_trade_pnl': 0,
            'avg_winning_trade': 0,
            'avg_losing_trade': 0,
            'max_gain': 0,
            'max_loss': 0,
            'profit_factor': 0,
            'backtest_period': f"{df['date'].min()} to {df['date'].max()}",
            'trades': trades
        }
        
        if len(trades) == 0:
            return stats
        
        winning_trades = [t for t in trades if t['pnl_pct'] > 0]
        losing_trades = [t for t in trades if t['pnl_pct'] < 0]
        
        stats['winning_trades'] = len(winning_trades)
        stats['losing_trades'] = len(losing_trades)
        stats['total_pnl'] = sum([t['pnl_pct'] for t in trades])
        stats['total_pnl_pct'] = sum([t['pnl_pct'] for t in trades])
        
        if len(trades) > 0:
            stats['avg_trade_pnl'] = stats['total_pnl_pct'] / len(trades)
            stats['win_rate'] = len(winning_trades) / len(trades) * 100
        
        if len(winning_trades) > 0:
            stats['avg_winning_trade'] = sum([t['pnl_pct'] for t in winning_trades]) / len(winning_trades)
            stats['max_gain'] = max([t['pnl_pct'] for t in winning_trades])
        
        if len(losing_trades) > 0:
            stats['avg_losing_trade'] = sum([t['pnl_pct'] for t in losing_trades]) / len(losing_trades)
            stats['max_loss'] = min([t['pnl_pct'] for t in losing_trades])
        
        # Profit factor
        gross_profit = sum([t['pnl_pct'] for t in winning_trades]) if winning_trades else 0
        gross_loss = abs(sum([t['pnl_pct'] for t in losing_trades])) if losing_trades else 0
        
        if gross_loss != 0:
            stats['profit_factor'] = gross_profit / gross_loss
        else:
            stats['profit_factor'] = gross_profit if gross_profit > 0 else 0
        
        return stats
    
    def backtest_all_tickers(self) -> Dict[str, Dict]:
        """Run backtest for all available tickers"""
        results = {}
        
        # Get all ticker files
        csv_files = [f for f in os.listdir(self.data_folder) if f.endswith('_daily.csv')]
        tickers = [f.replace('_daily.csv', '') for f in csv_files]
        
        print(f"Found {len(tickers)} tickers. Starting backtest...")
        print("=" * 80)
        
        for idx, ticker in enumerate(tickers, 1):
            try:
                print(f"[{idx}/{len(tickers)}] Testing {ticker}...", end=' ', flush=True)
                stats = self.backtest_ticker(ticker)
                results[ticker] = stats
                print(f"✓ ({stats['total_trades']} trades)")
            except Exception as e:
                print(f"✗ Error: {str(e)}")
                results[ticker] = {'ticker': ticker, 'error': str(e)}
        
        return results
    
    def print_individual_stats(self, results: Dict[str, Dict]):
        """Print statistics for individual tickers"""
        print("\n" + "=" * 120)
        print("INDIVIDUAL TICKER STATISTICS")
        print("=" * 120)
        
        # Sort by total profit
        sorted_results = sorted(
            [r for r in results.values() if 'error' not in r],
            key=lambda x: x['total_pnl_pct'],
            reverse=True
        )
        
        print(f"\n{'Ticker':<10} {'Trades':<8} {'Win%':<8} {'Avg Pnl%':<10} "
              f"{'Total Pnl%':<12} {'Max Gain%':<10} {'Max Loss%':<10} {'Profit Factor':<14}")
        print("-" * 120)
        
        for stats in sorted_results:
            if 'error' in stats:
                continue
            
            print(f"{stats['ticker']:<10} {stats['total_trades']:<8} "
                  f"{stats['win_rate']:<8.2f} {stats['avg_trade_pnl']:<10.2f} "
                  f"{stats['total_pnl_pct']:<12.2f} {stats['max_gain']:<10.2f} "
                  f"{stats['max_loss']:<10.2f} {stats['profit_factor']:<14.2f}")
    
    def print_overall_stats(self, results: Dict[str, Dict]):
        """Print overall strategy statistics"""
        print("\n" + "=" * 120)
        print("OVERALL STRATEGY STATISTICS")
        print("=" * 120)
        
        valid_results = [r for r in results.values() if 'error' not in r]
        
        if len(valid_results) == 0:
            print("No valid results to display")
            return
        
        total_trades = sum([r['total_trades'] for r in valid_results])
        total_winning = sum([r['winning_trades'] for r in valid_results])
        total_losing = sum([r['losing_trades'] for r in valid_results])
        total_pnl = sum([r['total_pnl_pct'] for r in valid_results])
        
        print(f"\nTotal Tickers Backtested: {len(valid_results)}")
        print(f"Total Trades Executed: {total_trades}")
        print(f"Winning Trades: {total_winning} ({total_winning/total_trades*100:.2f}%)")
        print(f"Losing Trades: {total_losing} ({total_losing/total_trades*100:.2f}%)")
        
        print(f"\nTotal P&L (%): {total_pnl:.2f}%")
        print(f"Average P&L per Trade (%): {total_pnl/total_trades:.2f}%")
        
        # Winning and losing trades analysis
        all_winning = []
        all_losing = []
        
        for r in valid_results:
            all_winning.extend([t['pnl_pct'] for t in r['trades'] if t['pnl_pct'] > 0])
            all_losing.extend([t['pnl_pct'] for t in r['trades'] if t['pnl_pct'] < 0])
        
        if all_winning:
            print(f"Avg Winning Trade (%): {sum(all_winning)/len(all_winning):.2f}%")
        if all_losing:
            print(f"Avg Losing Trade (%): {sum(all_losing)/len(all_losing):.2f}%")
        
        # Profit factor
        gross_profit = sum(all_winning) if all_winning else 0
        gross_loss = abs(sum(all_losing)) if all_losing else 0
        profit_factor = gross_profit / gross_loss if gross_loss > 0 else 0
        
        print(f"Profit Factor: {profit_factor:.2f}")
        
        # Best and worst trades
        all_trades_pnl = all_winning + all_losing
        if all_trades_pnl:
            print(f"\nBest Trade (%): {max(all_trades_pnl):.2f}%")
            print(f"Worst Trade (%): {min(all_trades_pnl):.2f}%")
        
        # Top performers
        print("\n" + "-" * 120)
        print("TOP 10 TICKERS BY TOTAL P&L (%)")
        print("-" * 120)
        
        top_tickers = sorted(valid_results, key=lambda x: x['total_pnl_pct'], reverse=True)[:10]
        
        print(f"\n{'Rank':<5} {'Ticker':<10} {'Trades':<8} {'Win%':<8} {'Total Pnl%':<12}")
        print("-" * 120)
        
        for idx, stats in enumerate(top_tickers, 1):
            print(f"{idx:<5} {stats['ticker']:<10} {stats['total_trades']:<8} "
                  f"{stats['win_rate']:<8.2f} {stats['total_pnl_pct']:<12.2f}")
    
    def export_results_to_csv(self, results: Dict[str, Dict], output_file: str = "backtest_results.csv"):
        """Export results to CSV"""
        data = []
        
        for stats in results.values():
            if 'error' not in stats:
                data.append({
                    'Ticker': stats['ticker'],
                    'Total_Trades': stats['total_trades'],
                    'Winning_Trades': stats['winning_trades'],
                    'Losing_Trades': stats['losing_trades'],
                    'Win_Rate_%': round(stats['win_rate'], 2),
                    'Total_PnL_%': round(stats['total_pnl_pct'], 2),
                    'Avg_Trade_PnL_%': round(stats['avg_trade_pnl'], 2),
                    'Avg_Winning_Trade_%': round(stats['avg_winning_trade'], 2),
                    'Avg_Losing_Trade_%': round(stats['avg_losing_trade'], 2),
                    'Max_Gain_%': round(stats['max_gain'], 2),
                    'Max_Loss_%': round(stats['max_loss'], 2),
                    'Profit_Factor': round(stats['profit_factor'], 2),
                    'Backtest_Period': stats['backtest_period']
                })
        
        df = pd.DataFrame(data)
        df = df.sort_values('Total_PnL_%', ascending=False)
        df.to_csv(output_file, index=False)
        print(f"\nResults exported to {output_file}")
    
    def export_detailed_trades(self, results: Dict[str, Dict], output_file: str = "detailed_trades.csv"):
        """Export all trades to CSV for detailed analysis"""
        all_trades = []
        
        for ticker, stats in results.items():
            if 'error' not in stats:
                for trade in stats['trades']:
                    all_trades.append({
                        'Ticker': ticker,
                        'Entry_Date': trade['entry_date'],
                        'Entry_Price_A': round(trade['entry_price_a'], 2),
                        'Entry_Price_A1': round(trade['entry_price_a1'], 2) if trade['entry_price_a1'] else None,
                        'Exit_Date': trade['exit_date'],
                        'Exit_Price': round(trade['exit_price'], 2),
                        'Exit_Type': trade['exit_type'],
                        'PnL_%': round(trade['pnl_pct'], 2),
                        'SL_A': round(trade['sl_a'], 2),
                        'SL_A1': round(trade['sl_a1'], 2) if trade['sl_a1'] else None
                    })
        
        df = pd.DataFrame(all_trades)
        df.to_csv(output_file, index=False)
        print(f"Detailed trades exported to {output_file}")


def main():
    """Main execution"""
    print("\n" + "=" * 120)
    print("EMA STRATEGY BACKTEST - 20 YEARS OF DATA")
    print("Strategy: 20EMA > 50EMA, Entry at 50EMA (2 part), SL 3%/5%")
    print("=" * 120)
    
    # Initialize backtester
    backtester = EMABacktester(data_folder="data")
    
    # Run backtest for all tickers
    results = backtester.backtest_all_tickers()
    
    # Print statistics
    backtester.print_individual_stats(results)
    backtester.print_overall_stats(results)
    
    # Export results
    backtester.export_results_to_csv(results, "backtest_results.csv")
    backtester.export_detailed_trades(results, "detailed_trades.csv")
    
    print("\n" + "=" * 120)
    print("BACKTEST COMPLETE")
    print("=" * 120)


if __name__ == "__main__":
    main()
