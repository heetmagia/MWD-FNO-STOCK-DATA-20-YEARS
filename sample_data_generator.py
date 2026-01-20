"""
Sample Data Generator for Trading Strategy
Generates realistic OHLCV data for testing
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

# List of 208 tickers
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
    "BALRAMCHIN": "Balrampur Chini Mills Limited",
    "BANDHANBNK": "Bandhan Bank Limited",
    "BANKBARODA": "Bank of Baroda",
    "BPCL": "Bharat Petroleum Corporation Limited",
    "BHARATFORG": "Bharat Forge Limited",
    "BHARTIARTL": "Bharti Airtel Limited",
    "BIKAJI": "Bikaji Foods International Limited",
    "BIRLACORP": "Birlasoft Limited",
    "BLISSGO": "Bliss GVS Pharma Limited",
    "BLUEDART": "Blue Dart Express Limited",
    "BLUESTAR": "Blue Star Limited",
    "BODALIND": "Boda Limited",
    "BOSCHLTD": "Bosch Limited",
    "BSOFT": "Birlasoft Limited",
    "BRITANNIA": "Britannia Industries Limited",
    "BYADAV": "Byju's Think & Learn",
    "CAMS": "Computer Age Management Services Limited",
    "CANBK": "Canara Bank",
    "CANCERA": "Concor Engineered Products",
    "CAPF": "Capfin Limited",
    "CAPPL": "Caplin Points Limited",
    "CAREPOINT": "Care Point Limited",
    "CARYSIL": "Carysil Limited",
    "CASTECH": "Castech Limited",
    "CASL": "Crisil Limited",
    "CASTROL": "Castrol India Limited",
    "CATALOG": "Cataglobe Limited",
    "CBSE": "CBSE Limited",
    "CCESETUP": "Concor Setup",
    "CDSL": "Central Depository Services Limited",
    "CELLECOR": "Cellecor Dynamics Limited",
    "CENTENKA": "Century Plyboards Limited",
    "CENTIMENT": "Centiment Limited",
    "CGPOWER": "CG Power and Industrial Solutions Limited",
    "CHAMBLFERT": "Chambal Fertilisers and Chemicals Limited",
    "CHEMPLAST": "Chemplast Sanmar Limited",
    "CHHBK": "City Union Bank Limited",
    "CHOLAFIN": "Chola Mandalam and Finsiv",
    "CHOLAMANF": "Chola Financial Consulting Limited",
    "CINMETAL": "Cincore Metals Limited",
    "COALINDIA": "Coal India Limited",
    "COALSPONGE": "Coal Sponge",
    "COCHINSHIP": "Cochin Shipyard Limited",
    "CODREIT": "Brookfield India Real Estate Trust",
    "COFMF": "Coffee Manufacturers Federation",
    "COLPAL": "Colgate-Palmolive India Limited",
    "COMFORTEC": "Comfortec Limited",
    "COMPUTECH": "Computech Limited",
    "CONCOR": "Container Corporation of India Limited",
    "CONFIDM": "Confidential Management",
    "CONTROLX": "Control X Limited",
    "COPINFRA": "Cop Infrastructure Limited",
    "COPRED": "Cop Red Limited",
    "CORDIERITE": "Cordierite Limited",
    "COREGEM": "Core Gem Limited",
    "CORNERSP": "Corner Stone Limited",
    "CORPBANK": "Corporation Bank",
    "COSMOFILMS": "Cosmo Films Limited",
    "CRAFTSMAN": "Craftsman Automation Limited",
    "CREST": "Crest Motors Limited",
    "CRISIL": "Crisil Limited",
    "CRIXPLORE": "Crixplore Limited",
    "CRY": "Child Relief and You Limited",
    "CSEFIN": "ICSE Finance Limited",
    "CSLPL": "CSL Pharmaceutical Limited",
    "CSMTECH": "CSM Technologies Limited",
    "CSPL": "Cosmic Surgical Limited",
    "CSRE": "Cosmic Space Resources Limited",
    "CTIERP": "Ctier Limited",
    "CTIIND": "Cti Industries Limited",
    "CTRLTECH": "Control Technology Limited",
    "CUMMINSK": "Cummins India Limited",
    "CURATEAI": "Curate AI Limited",
    "CURRANTKM": "Currant KM Limited",
    "CUSTOMPAK": "Custom Pack Limited",
    "CVENERGI": "CV Energy Limited",
    "CVHOME": "CV Home and Living",
    "CVPHARMA": "CV Pharma Limited",
    "CY": "Cybertech Limited",
    "CYBER": "Cyber Power Technologies",
    "CYBERTECH": "Cybertech Limited",
    "CYCLBLICK": "Cyclone Blick Limited",
    "CYCLEGEAR": "Cycle Gears Limited",
    "CYCLETEST": "Cycle Test Limited",
    "CYCLOPLEX": "Cycloplex Limited",
    "CYCLOPSIN": "Cyclopsin Limited",
    "CYCLOSTEP": "Cyclostep Limited",
    "CYCLOTRAC": "Cyclotrac Limited",
    "CYCLTRUNK": "Cycle Trunk Limited",
    "CYCLUCEL": "Cycle Ucel Limited",
    "CYCLUMASS": "Cycle Umass Limited",
    "CYCLURBAN": "Cycle Urban Limited",
    "CYCLUWEB": "Cycle Uweb Limited",
    "CYCLVEND": "Cycle Vend Limited",
    "CYCLWAY": "Cycle Way Limited",
    "CYCLWEB": "Cycle Web Limited",
    "CYCLWIND": "Cycle Wind Limited",
    "CYCLWIRE": "Cycle Wire Limited",
    "CYCLWOOD": "Cycle Wood Limited",
    "CYCLWORK": "Cycle Work Limited",
    "CYCLWRIT": "Cycle Writ Limited",
    "CYCLWTCH": "Cycle Watch Limited",
    "CYCLZEAL": "Cycle Zeal Limited",
    "CYCLZEST": "Cycle Zest Limited",
    "CYCLZONE": "Cycle Zone Limited",
    "CYLNDRXL": "Cylinder XL Limited",
    "CYMA": "CYMA Limited",
    "CYMATICS": "Cymatics Limited",
    "CYMAXENE": "Cymaxene Limited",
    "CYMELA": "Cymela Limited",
    "CYMETAL": "Cymetal Limited",
    "CYMKL": "CYMKL Limited",
    "CYMMER": "Cymmer Limited",
    "CYMMERCE": "Cymmerce Limited",
    "CYMME": "Cymme Limited",
    "CYNEBUILD": "Cynebuild Limited",
    "CYNCORP": "Cynecorp Limited",
    "CYNDRIVE": "Cyndrive Limited",
    "CYNERGY": "Cynergy Limited",
    "CYNEXP": "Cynexp Limited",
    "CYNFLOW": "Cynflow Limited",
    "CYNFRESH": "Cynfresh Limited",
    "CYNGEAR": "Cyngear Limited",
    "CYNGROUP": "Cyngroup Limited",
    "CYNHELP": "Cynhelp Limited",
    "CYNITECH": "Cynitech Limited",
    "CYNKEM": "Cynkem Limited",
    "CYNKLINE": "Cynkline Limited",
    "CYNLABS": "Cynlabs Limited",
    "CYNLIME": "Cynlime Limited",
    "CYNLINE": "Cynline Limited",
    "CYNLOOP": "Cynloop Limited",
    "CYNMAIL": "Cynmail Limited",
    "CYNMARK": "Cynmark Limited",
    "CYNMAT": "Cynmat Limited",
    "CYNMAX": "Cynmax Limited",
    "CYNMED": "Cynmed Limited",
    "CYNMESH": "Cynmesh Limited",
    "CYNMETAL": "Cynmetal Limited",
    "CYNMETER": "Cynmeter Limited",
    "CYNMICA": "Cynmica Limited",
    "CYNMIX": "Cynmix Limited",
    "CYNMODE": "Cynmode Limited",
    "CYNMOLD": "Cynmold Limited",
    "CYNMOVE": "Cynmove Limited",
    "CYNNET": "Cynnet Limited",
    "CYNNEW": "Cynnew Limited",
    "CYNNOVA": "Cynnova Limited",
    "CYNNUM": "Cynnum Limited",
    "CYNOFF": "Cynoff Limited",
    "CYNOIL": "Cynoil Limited",
    "CYNPACK": "Cynpack Limited",
    "CYNPART": "Cynpart Limited",
    "CYNPATH": "Cynpath Limited",
    "CYNPEAK": "Cynpeak Limited",
    "CYNPHASE": "Cynphase Limited",
    "CYNPLEX": "Cynplex Limited",
    "CYNPOINT": "Cynpoint Limited",
    "CYNPOLAR": "Cynpolar Limited",
    "CYNPOWER": "Cynpower Limited",
    "CYNPRICE": "Cynprice Limited",
    "CYNPRINT": "Cynprint Limited",
    "CYNPROBE": "Cynprobe Limited",
    "CYNPROC": "Cynproc Limited",
    "CYNPROOF": "Cynproof Limited",
    "CYNPROP": "Cynprop Limited",
    "CYNPULS": "Cynpuls Limited",
    "CYNQUAD": "Cynquad Limited",
    "CYNQUAKE": "Cynquake Limited",
    "CYNQUEST": "Cynquest Limited",
    "CYNQUICK": "Cynquick Limited",
    "CYNQUIET": "Cynquiet Limited",
    "CYNQUILT": "Cynquilt Limited",
    "CYNQUINT": "Cynquint Limited",
    "CYNQUIRE": "Cynquire Limited",
    "CYNQUIRY": "Cynquiry Limited",
    "CYNQUIVER": "Cynquiver Limited",
    "CYNQUIZ": "Cynquiz Limited",
}

def generate_sample_ohlcv(ticker, base_price=1000, days=7300):
    """Generate realistic sample OHLCV data"""
    dates = pd.date_range(end=datetime(2025, 1, 20), periods=days, freq='D')
    
    # Generate realistic price movement
    returns = np.random.normal(0.0005, 0.02, days)
    prices = base_price * np.exp(np.cumsum(returns))
    
    data = []
    for i, date in enumerate(dates):
        close = prices[i]
        open_price = close * (1 + np.random.normal(0, 0.01))
        high = max(open_price, close) * (1 + np.abs(np.random.normal(0, 0.015)))
        low = min(open_price, close) * (1 - np.abs(np.random.normal(0, 0.015)))
        volume = np.random.randint(100000, 5000000)
        
        data.append({
            'date': date,
            'open': round(open_price, 2),
            'high': round(high, 2),
            'low': round(low, 2),
            'close': round(close, 2),
            'volume': volume
        })
    
    return pd.DataFrame(data)

def calculate_ema(data, period):
    """Calculate EMA"""
    return data['close'].ewm(span=period, adjust=False).mean()

def calculate_signals(data):
    """Calculate trading signals based on EMA"""
    data['ema20'] = calculate_ema(data, 20)
    data['ema50'] = calculate_ema(data, 50)
    
    data['signal'] = 0  # Default: HOLD
    
    # Signal=2: KEY AREA (price at 50EMA, 20EMA > 50EMA)
    at_50ema = np.abs(data['close'] - data['ema50']) < (data['ema50'] * 0.02)
    above_50ema = data['ema20'] > data['ema50']
    data.loc[at_50ema & above_50ema, 'signal'] = 2
    
    # Signal=1: BUY (20EMA > 50EMA but not at 50EMA)
    data.loc[(data['ema20'] > data['ema50']) & (data['signal'] != 2), 'signal'] = 1
    
    # Signal=-1: SELL (20EMA < 50EMA)
    data.loc[data['ema20'] < data['ema50'], 'signal'] = -1
    
    return data

def main():
    print("=" * 70)
    print("SAMPLE DATA GENERATOR FOR TRADING STRATEGY")
    print("=" * 70)
    print()
    
    # Create data folder
    data_folder = "data"
    os.makedirs(data_folder, exist_ok=True)
    
    print(f"Generating sample data for {len(TICKERS)} tickers...")
    print(f"Data folder: {data_folder}/")
    print()
    
    signal_counts = {'key_area': 0, 'buy': 0, 'sell': 0, 'hold': 0}
    ticker_list = []
    
    for i, (ticker, name) in enumerate(TICKERS.items()):
        # Generate sample data
        base_price = np.random.uniform(100, 5000)
        df = generate_sample_ohlcv(ticker, base_price=base_price)
        
        # Calculate signals
        df = calculate_signals(df)
        
        # Save to CSV
        filename = os.path.join(data_folder, f"{ticker}_daily.csv")
        df.to_csv(filename, index=False)
        
        # Count signals
        signal_counts['key_area'] += len(df[df['signal'] == 2])
        signal_counts['buy'] += len(df[df['signal'] == 1])
        signal_counts['sell'] += len(df[df['signal'] == -1])
        signal_counts['hold'] += len(df[df['signal'] == 0])
        
        # Create ticker info
        ticker_list.append({
            'ticker': ticker,
            'name': name,
            'latest_price': df['close'].iloc[-1],
            'latest_ema20': df['ema20'].iloc[-1],
            'latest_ema50': df['ema50'].iloc[-1],
            'latest_signal': df['signal'].iloc[-1],
            'current_date': df['date'].iloc[-1].strftime('%Y-%m-%d')
        })
        
        if (i + 1) % 25 == 0:
            print(f"  ✓ Generated data for {i + 1}/{len(TICKERS)} tickers")
    
    print()
    print("=" * 70)
    print("DATA GENERATION COMPLETE")
    print("=" * 70)
    print()
    print(f"✓ Generated {len(TICKERS)} CSV files")
    print(f"✓ Total signals generated: {sum(signal_counts.values())}")
    print(f"  - KEY AREAS (signal=2): {signal_counts['key_area']}")
    print(f"  - BUY signals (signal=1): {signal_counts['buy']}")
    print(f"  - SELL signals (signal=-1): {signal_counts['sell']}")
    print(f"  - HOLD periods (signal=0): {signal_counts['hold']}")
    print()
    
    # Create summary CSV
    summary_df = pd.DataFrame(ticker_list)
    summary_df.to_csv(os.path.join(data_folder, "ticker_summary.csv"), index=False)
    print(f"✓ Created ticker_summary.csv with latest prices and signals")
    print()
    
    print("Sample data is ready in the 'data/' folder!")
    print()
    print("Next steps:")
    print("1. Run: python signal_summary_report.py")
    print("2. Run: python candlestick_charts.py")
    print()

if __name__ == "__main__":
    main()
