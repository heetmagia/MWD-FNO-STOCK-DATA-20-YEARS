"""
Generate candlestick charts for ALL tickers
"""

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
from pathlib import Path
import sys

def load_ticker_data(ticker, data_folder="data"):
    """Load data for a specific ticker"""
    filepath = os.path.join(data_folder, f"{ticker}_daily.csv")
    
    if not os.path.exists(filepath):
        return None
    
    df = pd.read_csv(filepath)
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values('date').reset_index(drop=True)
    
    return df

def create_candlestick_chart(ticker, data_folder="data", last_months=12):
    """Create interactive candlestick chart with signals"""
    
    df = load_ticker_data(ticker, data_folder)
    if df is None or df.empty:
        return None
    
    # Get last N months
    df = df.tail(last_months * 20).reset_index(drop=True)  # ~20 trading days per month
    
    # Create figure with volume subplot
    fig = make_subplots(
        rows=2, cols=1,
        shared_xaxes=True,
        vertical_spacing=0.1,
        row_heights=[0.75, 0.25]
    )
    
    # Add candlestick
    fig.add_trace(
        go.Candlestick(
            x=df['date'],
            open=df['open'],
            high=df['high'],
            low=df['low'],
            close=df['close'],
            name='OHLC'
        ),
        row=1, col=1
    )
    
    # Add EMA 20
    fig.add_trace(
        go.Scatter(
            x=df['date'],
            y=df['ema20'],
            name='EMA(20)',
            line=dict(color='blue', width=2)
        ),
        row=1, col=1
    )
    
    # Add EMA 50
    fig.add_trace(
        go.Scatter(
            x=df['date'],
            y=df['ema50'],
            name='EMA(50)',
            line=dict(color='orange', width=2)
        ),
        row=1, col=1
    )
    
    # Add volume bars
    colors = ['red' if df['close'].iloc[i] < df['open'].iloc[i] else 'green' 
              for i in range(len(df))]
    
    fig.add_trace(
        go.Bar(
            x=df['date'],
            y=df['volume'],
            name='Volume',
            marker=dict(color=colors),
            showlegend=False
        ),
        row=2, col=1
    )
    
    # Add signal markers
    key_area = df[df['signal'] == 2]
    buy_signals = df[df['signal'] == 1]
    sell_signals = df[df['signal'] == -1]
    
    # Mark KEY AREAS
    if len(key_area) > 0:
        fig.add_trace(
            go.Scatter(
                x=key_area['date'],
                y=key_area['high'],
                mode='markers',
                name='KEY AREA',
                marker=dict(size=10, color='gold', symbol='diamond')
            ),
            row=1, col=1
        )
    
    # Mark BUY signals
    if len(buy_signals) > 0:
        fig.add_trace(
            go.Scatter(
                x=buy_signals['date'],
                y=buy_signals['low'],
                mode='markers',
                name='BUY',
                marker=dict(size=8, color='green', symbol='triangle-up')
            ),
            row=1, col=1
        )
    
    # Mark SELL signals
    if len(sell_signals) > 0:
        fig.add_trace(
            go.Scatter(
                x=sell_signals['date'],
                y=sell_signals['high'],
                mode='markers',
                name='SELL',
                marker=dict(size=8, color='red', symbol='triangle-down')
            ),
            row=1, col=1
        )
    
    # Update layout
    fig.update_layout(
        title=f"{ticker} - Candlestick Chart with EMA Signals",
        yaxis_title="Price",
        xaxis_title="Date",
        template="plotly_white",
        height=700,
        hovermode='x unified',
        font=dict(size=11)
    )
    
    # Save chart
    chart_folder = os.path.join(data_folder, "charts")
    os.makedirs(chart_folder, exist_ok=True)
    
    chart_path = os.path.join(chart_folder, f"{ticker}_chart.html")
    fig.write_html(chart_path)
    
    return chart_path

def main():
    """Generate charts for all tickers"""
    
    print("="*70)
    print("GENERATING CANDLESTICK CHARTS FOR ALL TICKERS")
    print("="*70)
    print()
    
    # Get all tickers
    data_folder = "data"
    csv_files = sorted(Path(data_folder).glob("*_daily.csv"))
    tickers = [f.name.replace('_daily.csv', '') for f in csv_files]
    
    print(f"Total tickers to process: {len(tickers)}")
    print()
    
    charts_created = 0
    errors = 0
    
    for i, ticker in enumerate(tickers, 1):
        try:
            path = create_candlestick_chart(ticker)
            if path:
                charts_created += 1
                if i % 25 == 0:
                    print(f"Progress: {i}/{len(tickers)} charts created")
        except Exception as e:
            errors += 1
            print(f"Error with {ticker}: {str(e)[:50]}")
    
    print()
    print("="*70)
    print("CHART GENERATION COMPLETE")
    print("="*70)
    print(f"Successfully created: {charts_created} charts")
    print(f"Errors encountered: {errors}")
    print(f"Total tickers: {len(tickers)}")
    print()
    print(f"Charts location: data/charts/")
    print()
    print("All charts are ready to view in your web browser!")
    print()

if __name__ == "__main__":
    main()
