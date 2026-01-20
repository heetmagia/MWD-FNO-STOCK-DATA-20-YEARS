"""
Upstox Multi-Ticker Strategy Data Fetcher
Fetches 20 years of historical data for 200+ tickers
Generates weekly and monthly closing prices
Implements signal-based strategy
"""

import requests
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import time
import os
from typing import Dict, List, Tuple

# ===== CONFIGURATION =====
API_KEY = "3207cbd1-e5e0-4e9b-9059-98c383c43830"
API_SECRET = "tc9y4ys42r"
REDIRECT_URI = "http://localhost"

# Access Token - Update this after running authentication
ACCESS_TOKEN = "YOUR_ACCESS_TOKEN_HERE"

# Ticker mapping
TICKERS = {
    "360ONE": "360 ONE WAM LIMITED",
    "ABB": "ABB India Limited",
    "APLAPOLLO": "APL Apollo Tubes Limited",
    "AUBANK": "AU Small Finance Bank Limited",
    "ADANIENSOL": "Adani Energy Solutions Limited",
    "ADANIENT": "Adani Enterprises Limited",
    "ADANIGREEN": "Adani Green Energy Limited",
    "ADANIPORTS": "Adani Ports and Special Economic Zone Limited",
    "ABCAPITAL": "Aditya Birla Capital Limited",
    "ALKEM": "Alkem Laboratories Limited",
    "AMBER": "Amber Enterprises India Limited",
    "AMBUJACEM": "Ambuja Cements Limited",
    "ANGELONE": "Angel One Limited",
    "APOLLOHOSP": "Apollo Hospitals Enterprise Limited",
    "ASHOKLEY": "Ashok Leyland Limited",
    "ASIANPAINT": "Asian Paints Limited",
    "ASTRAL": "Astral Limited",
    "AUROPHARMA": "Aurobindo Pharma Limited",
    "DMART": "Avenue Supermarts Limited",
    "AXISBANK": "Axis Bank Limited",
    "BSE": "BSE Limited",
    "BAJAJ-AUTO": "Bajaj Auto Limited",
    "BAJFINANCE": "Bajaj Finance Limited",
    "BAJAJFINSV": "Bajaj Finserv Limited",
    "BAJAJHLDNG": "Bajaj Holdings & Investment Limited",
    "BANDHANBNK": "Bandhan Bank Limited",
    "BANKBARODA": "Bank of Baroda",
    "BANKINDIA": "Bank of India",
    "BDL": "Bharat Dynamics Limited",
    "BEL": "Bharat Electronics Limited",
    "BHARATFORG": "Bharat Forge Limited",
    "BHEL": "Bharat Heavy Electricals Limited",
    "BPCL": "Bharat Petroleum Corporation Limited",
    "BHARTIARTL": "Bharti Airtel Limited",
    "BIOCON": "Biocon Limited",
    "BLUESTARCO": "Blue Star Limited",
    "BOSCHLTD": "Bosch Limited",
    "BRITANNIA": "Britannia Industries Limited",
    "CGPOWER": "CG Power and Industrial Solutions Limited",
    "CANBK": "Canara Bank",
    "CDSL": "Central Depository Services (India) Limited",
    "CHOLAFIN": "Cholamandalam Investment and Finance Company Limited",
    "CIPLA": "Cipla Limited",
    "COALINDIA": "Coal India Limited",
    "COFORGE": "Coforge Limited",
    "COLPAL": "Colgate Palmolive (India) Limited",
    "CAMS": "Computer Age Management Services Limited",
    "CONCOR": "Container Corporation of India Limited",
    "CROMPTON": "Crompton Greaves Consumer Electricals Limited",
    "CUMMINSIND": "Cummins India Limited",
    "DLF": "DLF Limited",
    "DABUR": "Dabur India Limited",
    "DALBHARAT": "Dalmia Bharat Limited",
    "DELHIVERY": "Delhivery Limited",
    "DIVISLAB": "Divi's Laboratories Limited",
    "DIXON": "Dixon Technologies (India) Limited",
    "DRREDDY": "Dr. Reddy's Laboratories Limited",
    "ETERNAL": "ETERNAL LIMITED",
    "EICHERMOT": "Eicher Motors Limited",
    "EXIDEIND": "Exide Industries Limited",
    "NYKAA": "FSN E-Commerce Ventures Limited",
    "FORTIS": "Fortis Healthcare Limited",
    "GAIL": "GAIL (India) Limited",
    "GMRAIRPORT": "GMR AIRPORTS LIMITED",
    "GLENMARK": "Glenmark Pharmaceuticals Limited",
    "GODREJCP": "Godrej Consumer Products Limited",
    "GODREJPROP": "Godrej Properties Limited",
    "GRASIM": "Grasim Industries Limited",
    "HCLTECH": "HCL Technologies Limited",
    "HDFCAMC": "HDFC Asset Management Company Limited",
    "HDFCBANK": "HDFC Bank Limited",
    "HDFCLIFE": "HDFC Life Insurance Company Limited",
    "HAVELLS": "Havells India Limited",
    "HEROMOTOCO": "Hero MotoCorp Limited",
    "HINDALCO": "Hindalco Industries Limited",
    "HAL": "Hindustan Aeronautics Limited",
    "HINDPETRO": "Hindustan Petroleum Corporation Limited",
    "HINDUNILVR": "Hindustan Unilever Limited",
    "HINDZINC": "Hindustan Zinc Limited",
    "POWERINDIA": "Hitachi Energy India Limited",
    "HUDCO": "Housing & Urban Development Corporation Limited",
    "ICICIBANK": "ICICI Bank Limited",
    "ICICIGI": "ICICI Lombard General Insurance Company Limited",
    "ICICIPRULI": "ICICI Prudential Life Insurance Company Limited",
    "IDFCFIRSTB": "IDFC First Bank Limited",
    "IIFL": "IIFL Finance Limited",
    "ITC": "ITC Limited",
    "INDIANB": "Indian Bank",
    "IEX": "Indian Energy Exchange Limited",
    "IOC": "Indian Oil Corporation Limited",
    "IRCTC": "Indian Railway Catering And Tourism Corporation Limited",
    "IRFC": "Indian Railway Finance Corporation Limited",
    "IREDA": "Indian Renewable Energy Development Agency Limited",
    "INDUSTOWER": "Indus Towers Limited",
    "INDUSINDBK": "IndusInd Bank Limited",
    "NAUKRI": "Info Edge (India) Limited",
    "INFY": "Infosys Limited",
    "INOXWIND": "Inox Wind Limited",
    "INDIGO": "InterGlobe Aviation Limited",
    "JINDALSTEL": "JINDAL STEEL LIMITED",
    "JSWENERGY": "JSW Energy Limited",
    "JSWSTEEL": "JSW Steel Limited",
    "JIOFIN": "Jio Financial Services Limited",
    "JUBLFOOD": "Jubilant Foodworks Limited",
    "KEI": "KEI Industries Limited",
    "KPITTECH": "KPIT Technologies Limited",
    "KALYANKJIL": "Kalyan Jewellers India Limited",
    "KAYNES": "Kaynes Technology India Limited",
    "KFINTECH": "Kfin Technologies Limited",
    "KOTAKBANK": "Kotak Mahindra Bank Limited",
    "LTF": "L&T Finance Limited",
    "LICHSGFIN": "LIC Housing Finance Limited",
    "LTIM": "LTIMindtree Limited",
    "LT": "Larsen & Toubro Limited",
    "LAURUSLABS": "Laurus Labs Limited",
    "LICI": "Life Insurance Corporation Of India",
    "LODHA": "Lodha Developers Limited",
    "LUPIN": "Lupin Limited",
    "M&M": "Mahindra & Mahindra Limited",
    "MANAPPURAM": "Manappuram Finance Limited",
    "MANKIND": "Mankind Pharma Limited",
    "MARICO": "Marico Limited",
    "MARUTI": "Maruti Suzuki India Limited",
    "MFSL": "Max Financial Services Limited",
    "MAXHEALTH": "Max Healthcare Institute Limited",
    "MAZDOCK": "Mazagon Dock Shipbuilders Limited",
    "MPHASIS": "MphasiS Limited",
    "MCX": "Multi Commodity Exchange of India Limited",
    "MUTHOOTFIN": "Muthoot Finance Limited",
    "NBCC": "NBCC (India) Limited",
    "NHPC": "NHPC Limited",
    "NMDC": "NMDC Limited",
    "NTPC": "NTPC Limited",
    "NATIONALUM": "National Aluminium Company Limited",
    "NESTLEIND": "Nestle India Limited",
    "NUVAMA": "Nuvama Wealth Management Limited",
    "OBEROIRLTY": "Oberoi Realty Limited",
    "ONGC": "Oil & Natural Gas Corporation Limited",
    "OIL": "Oil India Limited",
    "PAYTM": "One 97 Communications Limited",
    "OFSS": "Oracle Financial Services Software Limited",
    "POLICYBZR": "PB Fintech Limited",
    "PGEL": "PG Electroplast Limited",
    "PIIND": "PI Industries Limited",
    "PNBHOUSING": "PNB Housing Finance Limited",
    "PAGEIND": "Page Industries Limited",
    "PATANJALI": "Patanjali Foods Limited",
    "PERSISTENT": "Persistent Systems Limited",
    "PETRONET": "Petronet LNG Limited",
    "PIDILITIND": "Pidilite Industries Limited",
    "PPLPHARMA": "Piramal Pharma Limited",
    "POLYCAB": "Polycab India Limited",
    "PFC": "Power Finance Corporation Limited",
    "POWERGRID": "Power Grid Corporation of India Limited",
    "PREMIERENE": "Premier Energies Limited",
    "PRESTIGE": "Prestige Estates Projects Limited",
    "PNB": "Punjab National Bank",
    "RBLBANK": "RBL Bank Limited",
    "RECLTD": "REC Limited",
    "RVNL": "Rail Vikas Nigam Limited",
    "RELIANCE": "Reliance Industries Limited",
    "SBICARD": "SBI Cards and Payment Services Limited",
    "SBILIFE": "SBI Life Insurance Company Limited",
    "SHREECEM": "SHREE CEMENT LIMITED",
    "SRF": "SRF Limited",
    "SAMMAANCAP": "Sammaan Capital Limited",
    "MOTHERSON": "Samvardhana Motherson International Limited",
    "SHRIRAMFIN": "Shriram Finance Limited",
    "SIEMENS": "Siemens Limited",
    "SOLARINDS": "Solar Industries India Limited",
    "SONACOMS": "Sona BLW Precision Forgings Limited",
    "SBIN": "State Bank of India",
    "SAIL": "Steel Authority of India Limited",
    "SUNPHARMA": "Sun Pharmaceutical Industries Limited",
    "SUPREMEIND": "Supreme Industries Limited",
    "SUZLON": "Suzlon Energy Limited",
    "SWIGGY": "Swiggy Limited",
    "SYNGENE": "Syngene International Limited",
    "TATACONSUM": "TATA CONSUMER PRODUCTS LIMITED",
    "TVSMOTOR": "TVS Motor Company Limited",
    "TCS": "Tata Consultancy Services Limited",
    "TATAELXSI": "Tata Elxsi Limited",
    "TMPV": "Tata Motors Passenger Vehicles Limited",
    "TATAPOWER": "Tata Power Company Limited",
    "TATASTEEL": "Tata Steel Limited",
    "TATATECH": "Tata Technologies Limited",
    "TECHM": "Tech Mahindra Limited",
    "FEDERALBNK": "The Federal Bank Limited",
    "INDHOTEL": "The Indian Hotels Company Limited",
    "PHOENIXLTD": "The Phoenix Mills Limited",
    "TITAN": "Titan Company Limited",
    "TORNTPHARM": "Torrent Pharmaceuticals Limited",
    "TORNTPOWER": "Torrent Power Limited",
    "TRENT": "Trent Limited",
    "TIINDIA": "Tube Investments of India Limited",
    "UNOMINDA": "UNO Minda Limited",
    "UPL": "UPL Limited",
    "ULTRACEMCO": "UltraTech Cement Limited",
    "UNIONBANK": "Union Bank of India",
    "UNITDSPR": "United Spirits Limited",
    "VBL": "Varun Beverages Limited",
    "VEDL": "Vedanta Limited",
    "IDEA": "Vodafone Idea Limited",
    "VOLTAS": "Voltas Limited",
    "WAAREEENER": "Waaree Energies Limited",
    "WIPRO": "Wipro Limited",
    "YESBANK": "Yes Bank Limited",
    "ZYDUSLIFE": "Zydus Lifesciences Limited"
}


class UpstoxDataFetcher:
    """Fetches and processes historical data from Upstox API"""
    
    def __init__(self, access_token: str):
        self.access_token = access_token
        self.base_url = "https://api.upstox.com/v2"
        self.headers = {
            "Authorization": f"Bearer {access_token}"
        }
        self.data_folder = "data"
        os.makedirs(self.data_folder, exist_ok=True)
    
    def get_instrument_key(self, ticker: str) -> str:
        """Convert ticker symbol to NSE instrument key"""
        # NSE equity format: NSE_EQ|<ISIN>
        # For simplicity, we'll use the ticker directly with NSE_EQ prefix
        return f"NSE_EQ|{ticker}"
    
    def fetch_historical_data(self, ticker: str, years: int = 20) -> pd.DataFrame:
        """
        Fetch 20 years of historical daily data for a ticker
        """
        try:
            instrument_key = self.get_instrument_key(ticker)
            end_date = datetime.today()
            start_date = end_date - timedelta(days=years*365)
            
            url = f"{self.base_url}/historical-candle"
            
            params = {
                "instrument_key": instrument_key,
                "interval": "day",
                "from_date": start_date.strftime("%Y-%m-%d"),
                "to_date": end_date.strftime("%Y-%m-%d")
            }
            
            response = requests.get(url, headers=self.headers, params=params, timeout=10)
            
            if response.status_code != 200:
                print(f"Error fetching {ticker}: {response.status_code} - {response.text}")
                return pd.DataFrame()
            
            data = response.json()
            
            if "data" not in data or "candles" not in data["data"]:
                print(f"No data for {ticker}")
                return pd.DataFrame()
            
            # Create DataFrame from candles
            df = pd.DataFrame(
                data["data"]["candles"],
                columns=["timestamp", "open", "high", "low", "close", "volume", "oi"]
            )
            
            # Convert timestamp to datetime
            df['date'] = pd.to_datetime(df['timestamp'])
            df = df.drop('timestamp', axis=1)
            df = df.sort_values('date').reset_index(drop=True)
            
            print(f"✓ {ticker}: {len(df)} records fetched ({df['date'].min().date()} to {df['date'].max().date()})")
            
            return df
            
        except Exception as e:
            print(f"✗ Error fetching {ticker}: {str(e)}")
            return pd.DataFrame()
    
    def aggregate_weekly_closes(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Aggregate daily data to weekly closing prices
        Returns DataFrame with weekly data (Friday closes)
        """
        if df.empty:
            return pd.DataFrame()
        
        df_copy = df.copy()
        df_copy['week'] = df_copy['date'].dt.isocalendar().week
        df_copy['year'] = df_copy['date'].dt.year
        
        # Group by year and week, take the last (closing) price
        weekly = df_copy.groupby(['year', 'week']).agg({
            'date': 'last',
            'open': 'first',
            'high': 'max',
            'low': 'min',
            'close': 'last',
            'volume': 'sum'
        }).reset_index()
        
        weekly = weekly.drop(['year', 'week'], axis=1)
        weekly = weekly.sort_values('date').reset_index(drop=True)
        
        return weekly
    
    def aggregate_monthly_closes(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Aggregate daily data to monthly closing prices
        Returns DataFrame with monthly data (last day of month closes)
        """
        if df.empty:
            return pd.DataFrame()
        
        df_copy = df.copy()
        df_copy['year_month'] = df_copy['date'].dt.to_period('M')
        
        # Group by year-month, take the last (closing) price
        monthly = df_copy.groupby('year_month').agg({
            'date': 'last',
            'open': 'first',
            'high': 'max',
            'low': 'min',
            'close': 'last',
            'volume': 'sum'
        }).reset_index()
        
        monthly = monthly.drop('year_month', axis=1)
        monthly = monthly.sort_values('date').reset_index(drop=True)
        
        return monthly
    
    def calculate_signals(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate trading signals based on Exponential Moving Averages (EMA)
        Signals: 
            1 = Buy (Price at/near 50EMA with 20EMA > 50EMA)
            0 = Hold
            -1 = Sell
        Special marker: 2 = Price at 50EMA with bullish crossover (20EMA > 50EMA)
        """
        if df.empty:
            return pd.DataFrame()
        
        df_copy = df.copy()
        
        # Calculate EMA (20-period and 50-period)
        df_copy['ema_20'] = df_copy['close'].ewm(span=20, adjust=False).mean()
        df_copy['ema_50'] = df_copy['close'].ewm(span=50, adjust=False).mean()
        
        # Initialize signal column
        df_copy['signal'] = 0
        
        # Main signal logic
        # Buy signal (1): 20EMA > 50EMA (bullish trend)
        df_copy.loc[df_copy['ema_20'] > df_copy['ema_50'], 'signal'] = 1
        
        # Sell signal (-1): 20EMA < 50EMA (bearish trend)
        df_copy.loc[df_copy['ema_20'] < df_copy['ema_50'], 'signal'] = -1
        
        # Special marker (2): Price at/near 50EMA AND 20EMA > 50EMA (KEY AREA)
        # Tolerance: ±2% of price from 50EMA
        tolerance = df_copy['ema_50'] * 0.02
        at_ema_50 = (df_copy['close'] >= df_copy['ema_50'] - tolerance) & \
                    (df_copy['close'] <= df_copy['ema_50'] + tolerance)
        bullish_ema = df_copy['ema_20'] > df_copy['ema_50']
        df_copy.loc[at_ema_50 & bullish_ema, 'signal'] = 2
        
        # Calculate returns
        df_copy['returns'] = df_copy['close'].pct_change() * 100
        
        # Add EMA distance metrics
        df_copy['price_to_ema50_pct'] = ((df_copy['close'] - df_copy['ema_50']) / df_copy['ema_50']) * 100
        df_copy['ema20_ema50_diff'] = df_copy['ema_20'] - df_copy['ema_50']
        
        return df_copy
    
    def save_to_csv(self, df: pd.DataFrame, ticker: str, data_type: str):
        """Save dataframe to CSV file"""
        if df.empty:
            return
        
        filename = os.path.join(self.data_folder, f"{ticker}_{data_type}.csv")
        df.to_csv(filename, index=False)
        print(f"  → Saved: {filename}")


def main():
    """Main execution function"""
    
    print("=" * 70)
    print("UPSTOX MULTI-TICKER STRATEGY DATA FETCHER")
    print("=" * 70)
    print(f"Access Token: {ACCESS_TOKEN}")
    print(f"Total Tickers: {len(TICKERS)}")
    print()
    
    if ACCESS_TOKEN == "YOUR_ACCESS_TOKEN_HERE":
        print("⚠️  ERROR: Please update ACCESS_TOKEN in the script")
        print("   Run get_token.py first to obtain a valid access token")
        return
    
    fetcher = UpstoxDataFetcher(ACCESS_TOKEN)
    
    # Summary statistics
    summary = {
        'ticker': [],
        'daily_records': [],
        'weekly_records': [],
        'monthly_records': [],
        'date_range': []
    }
    
    print("\nFetching data for all tickers...")
    print("-" * 70)
    
    for i, (ticker, name) in enumerate(TICKERS.items(), 1):
        print(f"\n[{i}/{len(TICKERS)}] {ticker} - {name}")
        
        # Fetch daily data
        daily_df = fetcher.fetch_historical_data(ticker, years=20)
        
        if not daily_df.empty:
            # Calculate signals on daily data
            daily_with_signals = fetcher.calculate_signals(daily_df)
            
            # Save daily data
            fetcher.save_to_csv(daily_with_signals, ticker, "daily")
            
            # Generate and save weekly data
            weekly_df = fetcher.aggregate_weekly_closes(daily_df)
            weekly_with_signals = fetcher.calculate_signals(weekly_df)
            fetcher.save_to_csv(weekly_with_signals, ticker, "weekly")
            
            # Generate and save monthly data
            monthly_df = fetcher.aggregate_monthly_closes(daily_df)
            monthly_with_signals = fetcher.calculate_signals(monthly_df)
            fetcher.save_to_csv(monthly_with_signals, ticker, "monthly")
            
            # Collect summary
            summary['ticker'].append(ticker)
            summary['daily_records'].append(len(daily_with_signals))
            summary['weekly_records'].append(len(weekly_with_signals))
            summary['monthly_records'].append(len(monthly_with_signals))
            summary['date_range'].append(f"{daily_df['date'].min().date()} to {daily_df['date'].max().date()}")
        
        # Rate limiting
        time.sleep(0.5)
    
    # Save summary
    print("\n" + "=" * 70)
    summary_df = pd.DataFrame(summary)
    summary_file = os.path.join(fetcher.data_folder, "summary.csv")
    summary_df.to_csv(summary_file, index=False)
    print(f"✓ Summary saved to: {summary_file}")
    
    print("\n" + "=" * 70)
    print("SUMMARY STATISTICS")
    print("=" * 70)
    print(summary_df.to_string(index=False))
    print(f"\nTotal tickers processed: {len(summary_df)}")
    print(f"Data folder: {fetcher.data_folder}")
    print("=" * 70)


if __name__ == "__main__":
    main()
