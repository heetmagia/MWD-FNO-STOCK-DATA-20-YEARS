"""
Data Loader Utilities
Easy functions to load and work with generated strategy data
"""

import pandas as pd
import numpy as np
import os
from typing import Dict, List, Optional
from datetime import datetime


class DataLoader:
    """Utility class for loading and processing strategy data"""
    
    def __init__(self, data_folder: str = "strategy_data"):
        self.data_folder = data_folder
    
    def load_ticker_data(self, ticker: str, timeframe: str = 'daily') -> pd.DataFrame:
        """
        Load data for a single ticker
        
        Parameters:
        -----------
        ticker : str
            Ticker symbol (e.g., 'HDFCBANK')
        timeframe : str
            'daily', 'weekly', or 'monthly'
        
        Returns:
        --------
        pd.DataFrame
            DataFrame with OHLCV data and signals
        """
        filepath = os.path.join(self.data_folder, f"{ticker}_{timeframe}.csv")
        
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Data file not found: {filepath}")
        
        df = pd.read_csv(filepath)
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values('date').reset_index(drop=True)
        
        return df
    
    def load_all_tickers(self, timeframe: str = 'daily') -> Dict[str, pd.DataFrame]:
        """
        Load data for all tickers
        
        Parameters:
        -----------
        timeframe : str
            'daily', 'weekly', or 'monthly'
        
        Returns:
        --------
        Dict[str, pd.DataFrame]
            Dictionary with ticker as key and DataFrame as value
        """
        data = {}
        
        for filename in os.listdir(self.data_folder):
            if filename.endswith(f"_{timeframe}.csv"):
                ticker = filename.replace(f"_{timeframe}.csv", "")
                filepath = os.path.join(self.data_folder, filename)
                
                try:
                    df = pd.read_csv(filepath)
                    df['date'] = pd.to_datetime(df['date'])
                    data[ticker] = df
                except Exception as e:
                    print(f"Error loading {ticker}: {e}")
        
        return data
    
    def get_latest_signal(self, ticker: str, timeframe: str = 'daily') -> Dict:
        """
        Get the latest signal for a ticker
        
        Parameters:
        -----------
        ticker : str
            Ticker symbol
        timeframe : str
            'daily', 'weekly', or 'monthly'
        
        Returns:
        --------
        Dict
            Contains: date, close, signal, signal_name, returns
        """
        df = self.load_ticker_data(ticker, timeframe)
        latest = df.iloc[-1]
        
        signal_name = {1: 'BUY', 0: 'HOLD', -1: 'SELL'}.get(int(latest.get('signal', 0)), 'UNKNOWN')
        
        return {
            'ticker': ticker,
            'date': latest['date'],
            'close': latest['close'],
            'signal': int(latest.get('signal', 0)),
            'signal_name': signal_name,
            'returns': latest.get('returns', 0)
        }
    
    def get_buy_signals(self, timeframe: str = 'daily', recent: int = None) -> pd.DataFrame:
        """
        Get all current BUY signals
        
        Parameters:
        -----------
        timeframe : str
            'daily', 'weekly', or 'monthly'
        recent : int
            If provided, only show signals from last N trading periods
        
        Returns:
        --------
        pd.DataFrame
            DataFrame with all buy signals sorted by date
        """
        all_data = self.load_all_tickers(timeframe)
        buy_signals = []
        
        for ticker, df in all_data.items():
            if recent:
                df = df.tail(recent)
            
            buy_rows = df[df['signal'] == 1][['date', 'close', 'returns']].copy()
            buy_rows['ticker'] = ticker
            buy_signals.append(buy_rows)
        
        if buy_signals:
            result = pd.concat(buy_signals, ignore_index=True)
            return result.sort_values('date', ascending=False)
        else:
            return pd.DataFrame()
    
    def get_sell_signals(self, timeframe: str = 'daily', recent: int = None) -> pd.DataFrame:
        """
        Get all current SELL signals
        
        Parameters:
        -----------
        timeframe : str
            'daily', 'weekly', or 'monthly'
        recent : int
            If provided, only show signals from last N trading periods
        
        Returns:
        --------
        pd.DataFrame
            DataFrame with all sell signals sorted by date
        """
        all_data = self.load_all_tickers(timeframe)
        sell_signals = []
        
        for ticker, df in all_data.items():
            if recent:
                df = df.tail(recent)
            
            sell_rows = df[df['signal'] == -1][['date', 'close', 'returns']].copy()
            sell_rows['ticker'] = ticker
            sell_signals.append(sell_rows)
        
        if sell_signals:
            result = pd.concat(sell_signals, ignore_index=True)
            return result.sort_values('date', ascending=False)
        else:
            return pd.DataFrame()
    
    def get_ticker_performance(self, ticker: str, timeframe: str = 'daily') -> Dict:
        """
        Get performance metrics for a ticker
        
        Parameters:
        -----------
        ticker : str
            Ticker symbol
        timeframe : str
            'daily', 'weekly', or 'monthly'
        
        Returns:
        --------
        Dict
            Performance metrics: total_return, volatility, win_rate, etc.
        """
        df = self.load_ticker_data(ticker, timeframe)
        returns = df['returns'].dropna()
        
        if len(returns) == 0:
            return {}
        
        total_return = ((df['close'].iloc[-1] / df['close'].iloc[0]) - 1) * 100
        
        return {
            'ticker': ticker,
            'total_records': len(df),
            'date_range': f"{df['date'].min().date()} to {df['date'].max().date()}",
            'current_price': df['close'].iloc[-1],
            'total_return': total_return,
            'avg_return': returns.mean(),
            'volatility': returns.std(),
            'max_return': returns.max(),
            'min_return': returns.min(),
            'win_rate': (returns > 0).sum() / len(returns) * 100,
            'avg_volume': df['volume'].mean() if 'volume' in df.columns else 0,
            'high_52w': df['close'].tail(52).max() if len(df) >= 52 else df['close'].max(),
            'low_52w': df['close'].tail(52).min() if len(df) >= 52 else df['close'].min()
        }
    
    def compare_tickers(self, tickers: List[str], metric: str = 'total_return', timeframe: str = 'daily') -> pd.DataFrame:
        """
        Compare performance across multiple tickers
        
        Parameters:
        -----------
        tickers : List[str]
            List of ticker symbols
        metric : str
            Performance metric to compare ('total_return', 'volatility', 'win_rate', etc.)
        timeframe : str
            'daily', 'weekly', or 'monthly'
        
        Returns:
        --------
        pd.DataFrame
            Comparison table sorted by metric
        """
        results = []
        
        for ticker in tickers:
            try:
                perf = self.get_ticker_performance(ticker, timeframe)
                if perf:
                    results.append(perf)
            except:
                pass
        
        df = pd.DataFrame(results)
        df = df.sort_values(metric, ascending=False)
        
        return df
    
    def get_summary(self) -> pd.DataFrame:
        """
        Load the summary file with all tickers
        
        Returns:
        --------
        pd.DataFrame
            Summary statistics for all tickers
        """
        summary_path = os.path.join(self.data_folder, 'summary.csv')
        
        if os.path.exists(summary_path):
            return pd.read_csv(summary_path)
        else:
            return pd.DataFrame()


# Example usage functions
def print_latest_signals(timeframe: str = 'daily'):
    """Print latest signals for all tickers"""
    loader = DataLoader()
    all_data = loader.load_all_tickers(timeframe)
    
    print(f"\nLATEST SIGNALS ({timeframe.upper()}):")
    print("=" * 60)
    
    for ticker in sorted(all_data.keys())[:20]:  # Show first 20
        signal_info = loader.get_latest_signal(ticker, timeframe)
        signal_emoji = {'BUY': '🟢', 'SELL': '🔴', 'HOLD': '🟡'}.get(signal_info['signal_name'], '⚪')
        
        print(f"{signal_emoji} {ticker:12} | Price: {signal_info['close']:8.2f} | "
              f"Signal: {signal_info['signal_name']:4} | Return: {signal_info['returns']:+.2f}%")


def print_top_performers(timeframe: str = 'daily', top_n: int = 10):
    """Print top performing tickers"""
    loader = DataLoader()
    all_data = loader.load_all_tickers(timeframe)
    
    results = []
    for ticker, df in all_data.items():
        total_return = ((df['close'].iloc[-1] / df['close'].iloc[0]) - 1) * 100
        results.append({'ticker': ticker, 'total_return': total_return})
    
    df = pd.DataFrame(results).sort_values('total_return', ascending=False)
    
    print(f"\nTOP {top_n} PERFORMERS ({timeframe.upper()}):")
    print("=" * 40)
    for idx, row in df.head(top_n).iterrows():
        print(f"{row['ticker']:12} | Return: {row['total_return']:+.2f}%")


def print_latest_buy_signals(timeframe: str = 'daily'):
    """Print recent BUY signals"""
    loader = DataLoader()
    buy_sigs = loader.get_buy_signals(timeframe, recent=5)
    
    print(f"\nRECENT BUY SIGNALS ({timeframe.upper()}):")
    print("=" * 60)
    
    if not buy_sigs.empty:
        for idx, row in buy_sigs.head(10).iterrows():
            print(f"🟢 {row['ticker']:12} | Date: {row['date'].date()} | "
                  f"Price: {row['close']:8.2f} | Return: {row['returns']:+.2f}%")
    else:
        print("No recent buy signals found")


# Main example
if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("STRATEGY DATA LOADER - EXAMPLE USAGE")
    print("=" * 60)
    
    try:
        # Print latest signals
        print_latest_signals('daily')
        
        # Print top performers
        print_top_performers('daily', top_n=10)
        
        # Print recent buy signals
        print_latest_buy_signals('daily')
        
        # Load single ticker
        print("\n" + "=" * 60)
        print("EXAMPLE: Load HDFCBANK data")
        print("=" * 60)
        
        loader = DataLoader()
        hdfcbank = loader.load_ticker_data('HDFCBANK', 'daily')
        perf = loader.get_ticker_performance('HDFCBANK', 'daily')
        
        print(f"\nTicker: HDFCBANK")
        print(f"Total Return: {perf['total_return']:.2f}%")
        print(f"Volatility: {perf['volatility']:.2f}%")
        print(f"Win Rate: {perf['win_rate']:.1f}%")
        print(f"Current Price: {perf['current_price']:.2f}")
        print(f"\nLast 5 rows:")
        print(hdfcbank[['date', 'close', 'signal', 'returns']].tail())
        
    except FileNotFoundError:
        print("\n❌ Data files not found. Please run strategy_fetcher.py first.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
