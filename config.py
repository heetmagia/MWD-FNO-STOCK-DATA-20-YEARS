"""
Configuration file for strategy parameters
Centralized configuration for easy customization
"""

from datetime import datetime, timedelta

# ===== UPSTOX API CONFIGURATION =====
UPSTOX_CONFIG = {
    'api_key': '3207cbd1-e5e0-4e9b-9059-98c383c43830',
    'api_secret': 'tc9y4ys42r',
    'redirect_uri': 'http://localhost:8000',
    'base_url': 'https://api.upstox.com/v2',
    'access_token': 'YOUR_ACCESS_TOKEN_HERE'  # Update this after authentication
}

# ===== DATA FETCHING CONFIGURATION =====
DATA_CONFIG = {
    'history_years': 20,  # Number of years of historical data to fetch
    'interval': 'day',  # Options: day, 5minute, 15minute, 30minute, 60minute
    'rate_limit_delay': 0.5,  # Delay between API calls in seconds
    'timeout': 10,  # Request timeout in seconds
    'max_retries': 3,  # Number of retries on failed requests
}

# ===== SIGNAL STRATEGY CONFIGURATION =====
SIGNAL_CONFIG = {
    'strategy': 'sma_crossover',  # Strategy type
    'sma_short': 20,  # Short-term moving average period
    'sma_long': 50,  # Long-term moving average period
    'buy_threshold': 1.0,  # Buy signal threshold
    'sell_threshold': -1.0,  # Sell signal threshold
    'signals': {
        'buy': 1,
        'hold': 0,
        'sell': -1
    }
}

# ===== ALTERNATIVE STRATEGIES (Commented) =====
"""
# RSI Strategy
RSI_CONFIG = {
    'period': 14,
    'overbought': 70,
    'oversold': 30
}

# MACD Strategy
MACD_CONFIG = {
    'fast_period': 12,
    'slow_period': 26,
    'signal_period': 9
}

# Bollinger Bands Strategy
BB_CONFIG = {
    'period': 20,
    'std_dev': 2
}
"""

# ===== TIMEFRAME AGGREGATION CONFIGURATION =====
TIMEFRAME_CONFIG = {
    'daily': {
        'enabled': True,
        'window': 1,
        'unit': 'day'
    },
    'weekly': {
        'enabled': True,
        'window': 7,
        'unit': 'day'
    },
    'monthly': {
        'enabled': True,
        'window': 30,
        'unit': 'day'
    }
}

# ===== OUTPUT CONFIGURATION =====
OUTPUT_CONFIG = {
    'data_folder': 'strategy_data',
    'reports_folder': 'strategy_data/reports',
    'export_format': 'csv',  # Options: csv, excel, parquet
    'include_columns': [
        'date', 'open', 'high', 'low', 'close', 'volume',
        'sma_short', 'sma_long', 'signal', 'returns'
    ],
    'decimal_places': 2
}

# ===== PERFORMANCE ANALYSIS CONFIGURATION =====
ANALYSIS_CONFIG = {
    'lookback_periods': {
        'short_term': 52,  # For weekly data
        'medium_term': 252,  # For daily data (1 year)
        'long_term': 1260  # For daily data (5 years)
    },
    'generate_reports': {
        'signal_report': True,
        'performance_report': True,
        'heatmap_data': True,
        'correlation_matrix': True
    },
    'report_frequency': 'daily'  # How often to generate reports
}

# ===== RISK MANAGEMENT CONFIGURATION =====
RISK_CONFIG = {
    'max_position_size': 0.05,  # 5% per position
    'stop_loss_percent': 2.0,  # 2% stop loss
    'take_profit_percent': 5.0,  # 5% take profit
    'position_limit': 10,  # Maximum concurrent positions
    'max_sector_exposure': 0.20  # Max 20% in any sector
}

# ===== NOTIFICATION CONFIGURATION =====
NOTIFICATION_CONFIG = {
    'email_alerts': False,
    'sms_alerts': False,
    'telegram_alerts': False,
    'desktop_alerts': True,
    'log_signals': True
}

# ===== LOGGING CONFIGURATION =====
LOGGING_CONFIG = {
    'log_level': 'INFO',  # DEBUG, INFO, WARNING, ERROR, CRITICAL
    'log_file': 'strategy.log',
    'log_format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'max_log_size_mb': 10,
    'backup_log_count': 5
}

# ===== BACKTESTING CONFIGURATION =====
BACKTEST_CONFIG = {
    'start_date': None,  # None = use earliest available data
    'end_date': None,  # None = use latest data
    'initial_capital': 100000,  # Starting capital in rupees
    'commission': 0.001,  # 0.1% commission per trade
    'slippage': 0.0005,  # 0.05% slippage
    'reinvest_profits': True,
    'benchmark_index': 'NIFTY50'
}

# ===== OPTIMIZATION CONFIGURATION =====
OPTIMIZATION_CONFIG = {
    'optimize': False,  # Set to True to run optimization
    'optimization_type': 'grid_search',  # grid_search, random_search, bayesian
    'parameters_to_optimize': {
        'sma_short': [10, 15, 20, 25],
        'sma_long': [40, 50, 60, 70],
    },
    'optimization_metric': 'sharpe_ratio'  # Metric to optimize for
}

# ===== SECTOR MAPPING =====
SECTOR_MAP = {
    # Banking
    'HDFCBANK': 'Banking', 'ICICIBANK': 'Banking', 'AXISBANK': 'Banking',
    'SBIN': 'Banking', 'KOTAKBANK': 'Banking', 'BANKINDIA': 'Banking',
    'BANKBARODA': 'Banking', 'CANBK': 'Banking',
    
    # IT
    'INFY': 'IT', 'TCS': 'IT', 'WIPRO': 'IT', 'HCLTECH': 'IT',
    'TECHM': 'IT', 'KPITTECH': 'IT', 'COFORGE': 'IT', 'LTIM': 'IT',
    
    # FMCG
    'HUL': 'FMCG', 'BRITANNIA': 'FMCG', 'NESTLEIND': 'FMCG',
    'MARICO': 'FMCG', 'DABUR': 'FMCG', 'ITC': 'FMCG',
    
    # Energy
    'RELIANCE': 'Energy', 'ONGC': 'Energy', 'BPCL': 'Energy',
    'HINDPETRO': 'Energy', 'IOC': 'Energy',
    
    # Pharma
    'DRREDDY': 'Pharma', 'SUNPHARMA': 'Pharma', 'CIPLA': 'Pharma',
    'AUROPHARMA': 'Pharma', 'LUPIN': 'Pharma',
    
    # Auto
    'MARUTI': 'Auto', 'M&M': 'Auto', 'BAJAJ-AUTO': 'Auto',
    'HEROMOTOCO': 'Auto', 'TVSMOTOR': 'Auto',
    
    # Infrastructure
    'LT': 'Infrastructure', 'DLF': 'Infrastructure', 'INDUSTOWER': 'Infrastructure',
    'ADANIPORTS': 'Infrastructure', 'ADANIGREEN': 'Infrastructure',
}

# ===== UTILITY FUNCTIONS =====

def get_config(key: str, default=None):
    """Get configuration value"""
    configs = {
        'upstox': UPSTOX_CONFIG,
        'data': DATA_CONFIG,
        'signal': SIGNAL_CONFIG,
        'output': OUTPUT_CONFIG,
        'analysis': ANALYSIS_CONFIG,
        'risk': RISK_CONFIG,
        'backtest': BACKTEST_CONFIG,
    }
    return configs.get(key, default)


def get_date_range(years: int = 20):
    """Get date range for historical data"""
    end_date = datetime.today()
    start_date = end_date - timedelta(days=years * 365)
    return start_date, end_date


def get_sector(ticker: str) -> str:
    """Get sector for a ticker"""
    return SECTOR_MAP.get(ticker, 'Other')


# Test configuration
if __name__ == "__main__":
    print("Configuration loaded successfully")
    print(f"Strategy: {SIGNAL_CONFIG['strategy']}")
    print(f"SMA Periods: {SIGNAL_CONFIG['sma_short']} / {SIGNAL_CONFIG['sma_long']}")
    print(f"Data folder: {OUTPUT_CONFIG['data_folder']}")
