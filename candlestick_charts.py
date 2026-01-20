"""
Candlestick Chart Generator with EMA Signals
Visualizes price action with 20EMA, 50EMA, and trading signals
"""

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
from datetime import datetime

class CandlestickChartGenerator:
    """Generate interactive candlestick charts with EMA signals"""
    
    def __init__(self, data_folder: str = "data"):
        self.data_folder = data_folder
        self.chart_folder = os.path.join(data_folder, "charts")
        os.makedirs(self.chart_folder, exist_ok=True)
    
    def load_ticker_data(self, ticker: str, timeframe: str = 'daily') -> pd.DataFrame:
        """Load data for a specific ticker and timeframe"""
        filepath = os.path.join(self.data_folder, f"{ticker}_{timeframe}.csv")
        
        if not os.path.exists(filepath):
            print(f"❌ File not found: {filepath}")
            return pd.DataFrame()
        
        df = pd.read_csv(filepath)
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values('date').reset_index(drop=True)
        
        return df
    
    def create_candlestick_chart(self, ticker: str, timeframe: str = 'monthly', last_n_periods: int = 60):
        """
        Create interactive candlestick chart with EMAs and signals
        
        Parameters:
        -----------
        ticker : str
            Ticker symbol
        timeframe : str
            'daily', 'weekly', or 'monthly'
        last_n_periods : int
            How many candles to display (e.g., 60 = last 60 months for monthly)
        """
        
        # Load data
        df = self.load_ticker_data(ticker, timeframe)
        
        if df.empty:
            print(f"❌ No data found for {ticker}")
            return
        
        # Get last N periods
        df = df.tail(last_n_periods).reset_index(drop=True)
        
        # Create figure with secondary y-axis for volume
        fig = make_subplots(
            rows=2, cols=1,
            shared_xaxes=True,
            vertical_spacing=0.08,
            row_heights=[0.7, 0.2],
            specs=[[{"secondary_y": False}], [{"secondary_y": False}]]
        )
        
        # Add candlestick
        fig.add_trace(
            go.Candlestick(
                x=df['date'],
                open=df['open'],
                high=df['high'],
                low=df['low'],
                close=df['close'],
                name='OHLC',
                showlegend=True
            ),
            row=1, col=1
        )
        
        # Add EMA 20 (faster, more responsive)
        fig.add_trace(
            go.Scatter(
                x=df['date'],
                y=df['ema_20'],
                name='EMA(20)',
                line=dict(color='blue', width=2),
                showlegend=True
            ),
            row=1, col=1
        )
        
        # Add EMA 50 (slower, shows trend)
        fig.add_trace(
            go.Scatter(
                x=df['date'],
                y=df['ema_50'],
                name='EMA(50)',
                line=dict(color='red', width=2),
                showlegend=True
            ),
            row=1, col=1
        )
        
        # Mark Buy signals (signal = 1)
        buy_signals = df[df['signal'] == 1]
        if not buy_signals.empty:
            fig.add_trace(
                go.Scatter(
                    x=buy_signals['date'],
                    y=buy_signals['close'],
                    mode='markers',
                    name='BUY (20EMA > 50EMA)',
                    marker=dict(
                        symbol='triangle-up',
                        size=12,
                        color='green',
                        line=dict(color='darkgreen', width=2)
                    ),
                    showlegend=True
                ),
                row=1, col=1
            )
        
        # Mark Sell signals (signal = -1)
        sell_signals = df[df['signal'] == -1]
        if not sell_signals.empty:
            fig.add_trace(
                go.Scatter(
                    x=sell_signals['date'],
                    y=sell_signals['close'],
                    mode='markers',
                    name='SELL (20EMA < 50EMA)',
                    marker=dict(
                        symbol='triangle-down',
                        size=12,
                        color='red',
                        line=dict(color='darkred', width=2)
                    ),
                    showlegend=True
                ),
                row=1, col=1
            )
        
        # Mark KEY AREA (signal = 2) - Price at 50EMA with 20EMA > 50EMA
        key_area = df[df['signal'] == 2]
        if not key_area.empty:
            fig.add_trace(
                go.Scatter(
                    x=key_area['date'],
                    y=key_area['close'],
                    mode='markers',
                    name='🎯 KEY AREA (Price at 50EMA + Bullish)',
                    marker=dict(
                        symbol='star',
                        size=16,
                        color='gold',
                        line=dict(color='orange', width=3)
                    ),
                    showlegend=True
                ),
                row=1, col=1
            )
        
        # Add Volume bars
        colors = ['green' if df['close'].iloc[i] >= df['open'].iloc[i] else 'red' 
                  for i in range(len(df))]
        
        fig.add_trace(
            go.Bar(
                x=df['date'],
                y=df['volume'],
                name='Volume',
                marker=dict(color=colors),
                showlegend=False,
                opacity=0.5
            ),
            row=2, col=1
        )
        
        # Update layout
        fig.update_layout(
            title=f"<b>{ticker} - {timeframe.upper()} Candlestick Chart with EMA Signals</b>",
            yaxis_title='Price (₹)',
            xaxis_title='Date',
            hovermode='x unified',
            height=800,
            template='plotly_white',
            font=dict(size=11),
            showlegend=True,
            legend=dict(
                orientation="v",
                yanchor="top",
                y=0.99,
                xanchor="left",
                x=0.01,
                bgcolor="rgba(255, 255, 255, 0.8)"
            )
        )
        
        # Update y-axes labels
        fig.update_yaxes(title_text="Price (₹)", row=1, col=1)
        fig.update_yaxes(title_text="Volume", row=2, col=1)
        
        # Save chart
        chart_filename = os.path.join(self.chart_folder, f"{ticker}_{timeframe}_chart.html")
        fig.write_html(chart_filename)
        
        print(f"✅ Chart created: {chart_filename}")
        return fig
    
    def create_comparison_charts(self, tickers: list, timeframe: str = 'monthly', last_n_periods: int = 60):
        """Create charts for multiple tickers"""
        print(f"\n{'='*70}")
        print(f"GENERATING CANDLESTICK CHARTS ({timeframe.upper()})")
        print(f"{'='*70}\n")
        
        for ticker in tickers:
            print(f"Creating chart for {ticker}...")
            self.create_candlestick_chart(ticker, timeframe, last_n_periods)
        
        print(f"\n{'='*70}")
        print(f"All charts saved to: {self.chart_folder}")
        print(f"{'='*70}")


def main():
    """Main execution"""
    
    print("\n" + "="*70)
    print("CANDLESTICK CHART GENERATOR WITH EMA SIGNALS")
    print("="*70)
    
    generator = CandlestickChartGenerator()
    
    # Check if data exists
    if not os.path.exists(generator.data_folder):
        print(f"❌ Data folder not found: {generator.data_folder}")
        print("Please run strategy_fetcher.py first to generate data")
        return
    
    # Tickers to visualize (top movers/popular ones)
    sample_tickers = [
        'HDFCBANK',
        'INFY',
        'TCS',
        'RELIANCE',
        'SBIN',
        'WIPRO',
        'ITC',
        'MARUTI',
        'AXISBANK',
        'DRREDDY'
    ]
    
    # Create monthly charts (60 months = 5 years)
    print("\nMONTHLY CHARTS (Last 5 Years):")
    print("-" * 70)
    generator.create_comparison_charts(sample_tickers, 'monthly', last_n_periods=60)
    
    # Create weekly charts for one ticker (optional)
    print("\n\nWEEKLY CHART (Last 2 Years - HDFCBANK):")
    print("-" * 70)
    generator.create_candlestick_chart('HDFCBANK', 'weekly', last_n_periods=100)
    
    # Create daily charts for one ticker (optional)
    print("\n\nDAILY CHART (Last 1 Year - INFY):")
    print("-" * 70)
    generator.create_candlestick_chart('INFY', 'daily', last_n_periods=250)
    
    print("\n" + "="*70)
    print("CHART INTERPRETATION:")
    print("="*70)
    print("""
Signal Legend:
  🟢 GREEN TRIANGLE UP   = BUY Signal (20EMA > 50EMA)
  🔴 RED TRIANGLE DOWN   = SELL Signal (20EMA < 50EMA)
  ⭐ GOLD STAR           = KEY AREA (Price touching 50EMA + Bullish)
  
  Blue Line  = EMA(20) - Fast moving average (responds to recent moves)
  Red Line   = EMA(50) - Slow moving average (shows overall trend)
  
Trading Logic:
  • When Blue (EMA20) crosses ABOVE Red (EMA50) → Bullish trend starts (BUY)
  • When Blue (EMA20) crosses BELOW Red (EMA50) → Bearish trend starts (SELL)
  • When Price touches Red (EMA50) while Blue > Red → KEY ENTRY AREA (⭐)
  
Volume:
  • Green bars = Up days (close > open)
  • Red bars = Down days (close < open)
  • Height = Volume strength
    """)
    
    print("\n" + "="*70)
    print("✅ All charts generated successfully!")
    print(f"Open the HTML files in: {generator.chart_folder}")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
