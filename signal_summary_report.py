"""
Ticker Signal Summary Report
Shows latest signals and key areas for all tickers
"""

import pandas as pd
import os
from datetime import datetime

class SignalSummaryReport:
    """Generate summary reports of trading signals"""
    
    def __init__(self, data_folder: str = "data"):
        self.data_folder = data_folder
    
    def load_ticker_data(self, ticker: str, timeframe: str = 'monthly') -> pd.DataFrame:
        """Load data for a specific ticker"""
        filepath = os.path.join(self.data_folder, f"{ticker}_{timeframe}.csv")
        
        if not os.path.exists(filepath):
            return pd.DataFrame()
        
        df = pd.read_csv(filepath)
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values('date').reset_index(drop=True)
        
        return df
    
    def get_signal_summary(self, ticker: str, timeframe: str = 'monthly'):
        """Get latest signal and metrics for a ticker"""
        df = self.load_ticker_data(ticker, timeframe)
        
        if df.empty:
            return None
        
        latest = df.iloc[-1]
        previous = df.iloc[-2] if len(df) > 1 else latest
        
        # Determine signal name
        signal = int(latest.get('signal', 0))
        if signal == 2:
            signal_name = "🎯 KEY AREA"
            signal_type = "BUY SIGNAL"
        elif signal == 1:
            signal_name = "🟢 BUY"
            signal_type = "Bullish"
        elif signal == -1:
            signal_name = "🔴 SELL"
            signal_type = "Bearish"
        else:
            signal_name = "⏸️ HOLD"
            signal_type = "Neutral"
        
        # Calculate metrics
        ema20 = latest.get('ema_20', 0)
        ema50 = latest.get('ema_50', 0)
        price_to_ema50 = ((latest['close'] - ema50) / ema50 * 100) if ema50 > 0 else 0
        ema_diff = ema20 - ema50
        
        # Trend direction
        if ema20 > ema50:
            trend = "↗️ UP"
        elif ema20 < ema50:
            trend = "↘️ DOWN"
        else:
            trend = "→ FLAT"
        
        # Distance from 50EMA
        if abs(price_to_ema50) < 2:
            distance_status = "🎯 AT 50EMA"
        elif price_to_ema50 > 0:
            distance_status = "📈 ABOVE 50EMA"
        else:
            distance_status = "📉 BELOW 50EMA"
        
        return {
            'ticker': ticker,
            'date': latest['date'],
            'close': latest['close'],
            'signal': signal,
            'signal_name': signal_name,
            'signal_type': signal_type,
            'trend': trend,
            'ema_20': ema20,
            'ema_50': ema50,
            'price_to_ema50_pct': price_to_ema50,
            'ema_diff': ema_diff,
            'distance_status': distance_status,
            'volume': latest.get('volume', 0),
            'returns': latest.get('returns', 0)
        }
    
    def generate_signal_report(self, timeframe: str = 'monthly'):
        """Generate report for all tickers"""
        print("\n" + "="*100)
        print(f"TRADING SIGNAL SUMMARY REPORT - {timeframe.upper()}")
        print("="*100)
        print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        
        # Load all tickers
        all_summaries = []
        
        for filename in os.listdir(self.data_folder):
            if filename.endswith(f"_{timeframe}.csv"):
                ticker = filename.replace(f"_{timeframe}.csv", "")
                summary = self.get_signal_summary(ticker, timeframe)
                if summary:
                    all_summaries.append(summary)
        
        if not all_summaries:
            print(f"❌ No data found for {timeframe} timeframe")
            return
        
        # Sort by signal importance (Key Area first, then Buy, then Hold, then Sell)
        signal_order = {2: 0, 1: 1, 0: 2, -1: 3}
        all_summaries.sort(key=lambda x: signal_order.get(x['signal'], 4))
        
        # Display by signal type
        print("\n" + "🎯 KEY AREAS (Price at 50EMA with Bullish Trend)".center(100))
        print("-"*100)
        self._print_signal_group(all_summaries, 2)
        
        print("\n" + "🟢 BUY SIGNALS (Bullish Trend)".center(100))
        print("-"*100)
        self._print_signal_group(all_summaries, 1)
        
        print("\n" + "⏸️  HOLD SIGNALS (Neutral)".center(100))
        print("-"*100)
        self._print_signal_group(all_summaries, 0)
        
        print("\n" + "🔴 SELL SIGNALS (Bearish Trend)".center(100))
        print("-"*100)
        self._print_signal_group(all_summaries, -1)
        
        # Summary statistics
        self._print_summary_stats(all_summaries)
        
        print("\n" + "="*100)
    
    def _print_signal_group(self, summaries, signal_value):
        """Print signals of a specific type"""
        group = [s for s in summaries if s['signal'] == signal_value]
        
        if not group:
            print("No signals in this category\n")
            return
        
        # Header
        print(f"{'Ticker':<12} {'Price':<12} {'EMA20':<12} {'EMA50':<12} {'Dist%':<10} {'Trend':<8} {'Volume':<12} {'Return%':<10}")
        print("-"*100)
        
        # Data rows
        for s in group[:10]:  # Show top 10
            print(f"{s['ticker']:<12} {s['close']:>11.2f} {s['ema_20']:>11.2f} {s['ema_50']:>11.2f} "
                  f"{s['price_to_ema50_pct']:>9.2f}% {s['trend']:<8} {s['volume']:>11.0f} {s['returns']:>9.2f}%")
        
        if len(group) > 10:
            print(f"\n... and {len(group) - 10} more")
        print()
    
    def _print_summary_stats(self, summaries):
        """Print summary statistics"""
        print("\n" + "📊 SUMMARY STATISTICS".center(100))
        print("-"*100)
        
        total = len(summaries)
        buy_signals = len([s for s in summaries if s['signal'] == 1 or s['signal'] == 2])
        sell_signals = len([s for s in summaries if s['signal'] == -1])
        hold_signals = len([s for s in summaries if s['signal'] == 0])
        key_areas = len([s for s in summaries if s['signal'] == 2])
        
        print(f"Total Tickers Analyzed: {total}")
        print(f"🎯 Key Areas (Best Entry): {key_areas} ({key_areas/total*100:.1f}%)")
        print(f"🟢 Buy Signals: {buy_signals} ({buy_signals/total*100:.1f}%)")
        print(f"⏸️  Hold Signals: {hold_signals} ({hold_signals/total*100:.1f}%)")
        print(f"🔴 Sell Signals: {sell_signals} ({sell_signals/total*100:.1f}%)")
        
        # Top performers
        print("\n📈 TOP 5 KEY AREAS (Most Promising Setups):")
        key_areas_list = [s for s in summaries if s['signal'] == 2]
        if key_areas_list:
            for i, s in enumerate(key_areas_list[:5], 1):
                print(f"  {i}. {s['ticker']:12} | Price: {s['close']:>10.2f} | "
                      f"Distance from EMA50: {s['price_to_ema50_pct']:>6.2f}% | Trend: {s['trend']}")
        else:
            print("  No key areas found currently")
        
        print()
    
    def get_ticker_trend_status(self, ticker: str, timeframe: str = 'monthly') -> str:
        """Get detailed trend status for a single ticker"""
        summary = self.get_signal_summary(ticker, timeframe)
        
        if not summary:
            return f"❌ No data for {ticker}"
        
        output = f"""
╔══════════════════════════════════════════════════════════════╗
║ TICKER: {summary['ticker']:<55} ║
╚══════════════════════════════════════════════════════════════╝

📊 PRICE & EMA STATUS:
  Current Price:        ₹{summary['close']:.2f}
  EMA(20):             ₹{summary['ema_20']:.2f}
  EMA(50):             ₹{summary['ema_50']:.2f}
  EMA Difference:      ₹{summary['ema_diff']:.2f}
  
📍 POSITION ANALYSIS:
  Distance from EMA50: {summary['price_to_ema50_pct']:.2f}%
  Status:              {summary['distance_status']}
  
🎯 SIGNAL STATUS:
  Current Signal:      {summary['signal_name']}
  Signal Type:         {summary['signal_type']}
  Trend Direction:     {summary['trend']}
  
💹 MARKET ACTIVITY:
  Volume:              {summary['volume']:,.0f}
  Daily Return:        {summary['returns']:.2f}%
  Date:                {summary['date'].strftime('%Y-%m-%d')}

═══════════════════════════════════════════════════════════════
"""
        return output


def main():
    """Main execution"""
    print("\n" + "="*100)
    print("TICKER SIGNAL SUMMARY ANALYZER")
    print("="*100)
    
    report = SignalSummaryReport()
    
    # Check if data exists
    if not os.path.exists(report.data_folder):
        print(f"❌ Data folder not found: {report.data_folder}")
        print("Please run strategy_fetcher.py first to generate data")
        return
    
    # Generate monthly report
    report.generate_signal_report('monthly')
    
    # Generate weekly report (optional)
    print("\n\n" + "="*100)
    print("Would you like to see weekly signals too? (Y/N)")
    print("="*100)
    
    # Uncomment to also show weekly
    # report.generate_signal_report('weekly')
    
    # Show detailed status for a specific ticker
    print("\n\n" + "="*100)
    print("DETAILED STATUS FOR SPECIFIC TICKERS")
    print("="*100)
    
    sample_tickers = ['HDFCBANK', 'INFY', 'TCS', 'RELIANCE', 'SBIN']
    
    for ticker in sample_tickers:
        print(report.get_ticker_trend_status(ticker, 'monthly'))


if __name__ == "__main__":
    main()
