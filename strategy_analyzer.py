"""
Strategy Signal Analysis
Analyzes and aggregates signals across all tickers
Generates consolidated trading reports
"""

import os
import pandas as pd
import numpy as np
from datetime import datetime
from typing import Dict, List


class StrategyAnalyzer:
    """Analyzes trading signals and generates reports"""
    
    def __init__(self, data_folder: str = "strategy_data"):
        self.data_folder = data_folder
        self.report_folder = os.path.join(data_folder, "reports")
        os.makedirs(self.report_folder, exist_ok=True)
    
    def load_all_data(self, data_type: str = "daily") -> Dict[str, pd.DataFrame]:
        """Load all CSV files for a specific data type (daily/weekly/monthly)"""
        data = {}
        
        for filename in os.listdir(self.data_folder):
            if filename.endswith(f"_{data_type}.csv") and filename != f"summary_{data_type}.csv":
                ticker = filename.replace(f"_{data_type}.csv", "")
                filepath = os.path.join(self.data_folder, filename)
                
                try:
                    df = pd.read_csv(filepath)
                    df['date'] = pd.to_datetime(df['date'])
                    data[ticker] = df
                except Exception as e:
                    print(f"Error loading {filename}: {e}")
        
        return data
    
    def get_latest_signal(self, df: pd.DataFrame) -> tuple:
        """Get the latest signal and price for a ticker"""
        if df.empty:
            return None, None, None, None
        
        latest = df.iloc[-1]
        return latest['date'], latest['close'], latest['signal'], latest.get('returns', 0)
    
    def generate_signal_report(self, data_type: str = "daily"):
        """Generate a report of current signals for all tickers"""
        print(f"\nGenerating {data_type.upper()} Signal Report...")
        
        data = self.load_all_data(data_type)
        
        signals = {
            'ticker': [],
            'date': [],
            'close': [],
            'signal': [],
            'signal_name': [],
            'returns': []
        }
        
        for ticker, df in sorted(data.items()):
            date, close, signal, returns = self.get_latest_signal(df)
            
            if date is not None:
                signal_name = "BUY" if signal == 1 else ("SELL" if signal == -1 else "HOLD")
                
                signals['ticker'].append(ticker)
                signals['date'].append(date)
                signals['close'].append(close)
                signals['signal'].append(signal)
                signals['signal_name'].append(signal_name)
                signals['returns'].append(returns)
        
        # Create DataFrame
        df_signals = pd.DataFrame(signals)
        df_signals = df_signals.sort_values('ticker')
        
        # Save report
        report_filename = os.path.join(self.report_folder, f"signal_report_{data_type}_{datetime.now().strftime('%Y%m%d')}.csv")
        df_signals.to_csv(report_filename, index=False)
        
        print(f"✓ Report saved: {report_filename}")
        
        # Print summary
        print(f"\n{data_type.upper()} SIGNAL SUMMARY:")
        print(f"{'Buy Signals:':<20} {(df_signals['signal'] == 1).sum()}")
        print(f"{'Sell Signals:':<20} {(df_signals['signal'] == -1).sum()}")
        print(f"{'Hold Signals:':<20} {(df_signals['signal'] == 0).sum()}")
        
        return df_signals
    
    def generate_performance_report(self, data_type: str = "monthly"):
        """Generate performance analysis report"""
        print(f"\nGenerating {data_type.upper()} Performance Report...")
        
        data = self.load_all_data(data_type)
        
        performance = {
            'ticker': [],
            'records': [],
            'current_price': [],
            'high_52w': [],
            'low_52w': [],
            'avg_volume': [],
            'total_return': [],
            'volatility': []
        }
        
        for ticker, df in sorted(data.items()):
            if len(df) > 0:
                # Get 52-week data if available
                weeks_52 = 52 if data_type == "weekly" else 12
                df_52w = df.tail(weeks_52)
                
                current_price = df['close'].iloc[-1]
                high_52w = df_52w['close'].max()
                low_52w = df_52w['close'].min()
                
                total_return = ((df['close'].iloc[-1] / df['close'].iloc[0]) - 1) * 100 if len(df) > 1 else 0
                volatility = df['returns'].std() if 'returns' in df.columns else 0
                avg_volume = df['volume'].mean() if 'volume' in df.columns else 0
                
                performance['ticker'].append(ticker)
                performance['records'].append(len(df))
                performance['current_price'].append(current_price)
                performance['high_52w'].append(high_52w)
                performance['low_52w'].append(low_52w)
                performance['avg_volume'].append(avg_volume)
                performance['total_return'].append(total_return)
                performance['volatility'].append(volatility)
        
        df_performance = pd.DataFrame(performance)
        df_performance = df_performance.sort_values('total_return', ascending=False)
        
        # Save report
        report_filename = os.path.join(self.report_folder, f"performance_{data_type}_{datetime.now().strftime('%Y%m%d')}.csv")
        df_performance.to_csv(report_filename, index=False)
        
        print(f"✓ Report saved: {report_filename}")
        
        # Print top performers
        print(f"\nTOP 10 PERFORMERS ({data_type.upper()}):")
        print(df_performance[['ticker', 'current_price', 'total_return', 'volatility']].head(10).to_string(index=False))
        
        print(f"\nTOP 10 LOSERS ({data_type.upper()}):")
        print(df_performance[['ticker', 'current_price', 'total_return', 'volatility']].tail(10).to_string(index=False))
        
        return df_performance
    
    def generate_heatmap_data(self, data_type: str = "monthly"):
        """Generate heatmap-ready data (sector performance)"""
        print(f"\nGenerating heatmap data for {data_type.upper()}...")
        
        data = self.load_all_data(data_type)
        
        heatmap = {
            'ticker': [],
            'signal': [],
            'returns': [],
            'price': []
        }
        
        for ticker, df in data.items():
            if not df.empty:
                latest = df.iloc[-1]
                heatmap['ticker'].append(ticker)
                heatmap['signal'].append(latest.get('signal', 0))
                heatmap['returns'].append(latest.get('returns', 0))
                heatmap['price'].append(latest['close'])
        
        df_heatmap = pd.DataFrame(heatmap)
        
        # Save heatmap data
        heatmap_filename = os.path.join(self.report_folder, f"heatmap_{data_type}_{datetime.now().strftime('%Y%m%d')}.csv")
        df_heatmap.to_csv(heatmap_filename, index=False)
        
        print(f"✓ Heatmap data saved: {heatmap_filename}")
        
        return df_heatmap


def main():
    """Main execution"""
    
    print("=" * 70)
    print("STRATEGY SIGNAL ANALYZER")
    print("=" * 70)
    print()
    
    analyzer = StrategyAnalyzer()
    
    # Check if data exists
    if not os.path.exists(analyzer.data_folder):
        print(f"❌ Error: {analyzer.data_folder} folder not found")
        print("Please run strategy_fetcher.py first to generate data")
        return
    
    # Generate reports for all data types
    for data_type in ["daily", "weekly", "monthly"]:
        print(f"\n{'=' * 70}")
        analyzer.generate_signal_report(data_type)
        print()
        analyzer.generate_performance_report(data_type)
        print()
        analyzer.generate_heatmap_data(data_type)
    
    print("\n" + "=" * 70)
    print("ALL REPORTS GENERATED SUCCESSFULLY")
    print(f"Reports saved to: {analyzer.report_folder}")
    print("=" * 70)


if __name__ == "__main__":
    main()
