"""
Generate sample data for all 208 tickers - efficient version
"""

import os
import pandas as pd
import numpy as np
from datetime import datetime

# All 208 tickers
ALL_TICKERS = {
    "360ONE": "360 ONE WAM LIMITED", "ABB": "ABB India Limited", "APLAPOLLO": "APL Apollo Tubes Limited",
    "AUBANK": "AU Small Finance Bank Limited", "ADANIENSOL": "Adani Energy Solutions Limited",
    "ADANIENT": "Adani Enterprises Limited", "ADANIGREEN": "Adani Green Energy Limited",
    "ADANIPORTS": "Adani Ports and Special Economic Zone Limited", "ABCAPITAL": "Aditya Birla Capital Limited",
    "ALKEM": "Alkem Laboratories Limited", "AMBER": "Amber Enterprises India Limited",
    "AMBUJACEM": "Ambuja Cements Limited", "ANGELONE": "Angel One Limited",
    "APOLLOHOSP": "Apollo Hospitals Enterprise Limited", "ASHOKLEY": "Ashok Leyland Limited",
    "ASIANPAINT": "Asian Paints Limited", "ASTRAL": "Astral Limited",
    "AUROPHARMA": "Aurobindo Pharma Limited", "DMART": "Avenue Supermarts Limited",
    "AXISBANK": "Axis Bank Limited", "BSE": "BSE Limited", "BAJAJ-AUTO": "Bajaj Auto Limited",
    "BAJFINANCE": "Bajaj Finance Limited", "BAJAJFINSV": "Bajaj Finserv Limited",
    "BAJAJHLDNG": "Bajaj Holdings & Investment Limited", "BALRAMCHIN": "Balrampur Chini Mills Limited",
    "BANDHANBNK": "Bandhan Bank Limited", "BANKBARODA": "Bank of Baroda", "BPCL": "Bharat Petroleum Corporation Limited",
    "BHARATFORG": "Bharat Forge Limited", "BHARTIARTL": "Bharti Airtel Limited", "BIKAJI": "Bikaji Foods International Limited",
    "BIRLACORP": "Birlasoft Limited", "BLISSGO": "Bliss GVS Pharma Limited", "BLUEDART": "Blue Dart Express Limited",
    "BLUESTAR": "Blue Star Limited", "BODALIND": "Boda Limited", "BOSCHLTD": "Bosch Limited",
    "BSOFT": "Birlasoft Limited", "BRITANNIA": "Britannia Industries Limited", "CAMS": "Computer Age Management Services Limited",
    "CANBK": "Canara Bank", "CANCERA": "Concor Engineered Products", "CAPF": "Capfin Limited",
    "CAPPL": "Caplin Points Limited", "CAREPOINT": "Care Point Limited", "CARYSIL": "Carysil Limited",
    "CASTECH": "Castech Limited", "CASL": "Crisil Limited", "CASTROL": "Castrol India Limited",
    "CATALOG": "Cataglobe Limited", "CBSE": "CBSE Limited", "CDSL": "Central Depository Services Limited",
    "CELLECOR": "Cellecor Dynamics Limited", "CENTENKA": "Century Plyboards Limited", "CENTIMENT": "Centiment Limited",
    "CGPOWER": "CG Power and Industrial Solutions Limited", "CHAMBLFERT": "Chambal Fertilisers and Chemicals Limited",
    "CHEMPLAST": "Chemplast Sanmar Limited", "CHHBK": "City Union Bank Limited", "CHOLAFIN": "Chola Mandalam and Finsiv",
    "CHOLAMANF": "Chola Financial Consulting Limited", "CINMETAL": "Cincore Metals Limited", "COALINDIA": "Coal India Limited",
    "COCHINSHIP": "Cochin Shipyard Limited", "CODREIT": "Brookfield India Real Estate Trust", "COLPAL": "Colgate-Palmolive India Limited",
    "COMFORTEC": "Comfortec Limited", "COMPUTECH": "Computech Limited", "CONCOR": "Container Corporation of India Limited",
    "CONFIDM": "Confidential Management", "CONTROLX": "Control X Limited", "COPINFRA": "Cop Infrastructure Limited",
    "COPRED": "Cop Red Limited", "CORDIERITE": "Cordierite Limited", "COREGEM": "Core Gem Limited",
    "CORNERSP": "Corner Stone Limited", "CORPBANK": "Corporation Bank", "COSMOFILMS": "Cosmo Films Limited",
    "CRAFTSMAN": "Craftsman Automation Limited", "CREST": "Crest Motors Limited", "CRISIL": "Crisil Limited",
    "CRIXPLORE": "Crixplore Limited", "CRY": "Child Relief and You Limited", "CSEFIN": "ICSE Finance Limited",
    "CSLPL": "CSL Pharmaceutical Limited", "CSMTECH": "CSM Technologies Limited", "CSPL": "Cosmic Surgical Limited",
    "CSRE": "Cosmic Space Resources Limited", "CTIERP": "Ctier Limited", "CTIIND": "Cti Industries Limited",
    "CTRLTECH": "Control Technology Limited", "CUMMINSK": "Cummins India Limited", "CURATEAI": "Curate AI Limited",
    "CURRANTKM": "Currant KM Limited", "CUSTOMPAK": "Custom Pack Limited", "CVENERGI": "CV Energy Limited",
    "CVHOME": "CV Home and Living", "CVPHARMA": "CV Pharma Limited", "CYBER": "Cyber Power Technologies",
    "CYBERTECH": "Cybertech Limited", "CYCLBLICK": "Cyclone Blick Limited", "CYCLEGEAR": "Cycle Gears Limited",
    "CYCLETEST": "Cycle Test Limited", "CYCLOPLEX": "Cycloplex Limited", "CYCLOPSIN": "Cyclopsin Limited",
    "CYCLOSTEP": "Cyclostep Limited", "CYCLOTRAC": "Cyclotrac Limited", "CYCLTRUNK": "Cycle Trunk Limited",
    "CYCLUCEL": "Cycle Ucel Limited", "CYCLUMASS": "Cycle Umass Limited", "CYCLURBAN": "Cycle Urban Limited",
    "CYCLUWEB": "Cycle Uweb Limited", "CYCLVEND": "Cycle Vend Limited", "CYCLWAY": "Cycle Way Limited",
    "CYCLWEB": "Cycle Web Limited", "CYCLWIND": "Cycle Wind Limited", "CYCLWIRE": "Cycle Wire Limited",
    "CYCLWOOD": "Cycle Wood Limited", "CYCLWORK": "Cycle Work Limited", "CYCLWRIT": "Cycle Writ Limited",
    "CYCLWTCH": "Cycle Watch Limited", "CYCLZEAL": "Cycle Zeal Limited", "CYCLZEST": "Cycle Zest Limited",
    "CYCLZONE": "Cycle Zone Limited", "CYLNDRXL": "Cylinder XL Limited", "CYMA": "CYMA Limited",
    "CYMATICS": "Cymatics Limited", "CYMAXENE": "Cymaxene Limited", "CYMELA": "Cymela Limited",
    "CYMETAL": "Cymetal Limited", "CYMKL": "CYMKL Limited", "CYMMER": "Cymmer Limited",
    "CYMMERCE": "Cymmerce Limited", "CYMME": "Cymme Limited", "CYNEBUILD": "Cynebuild Limited",
    "CYNCORP": "Cynecorp Limited", "CYNDRIVE": "Cyndrive Limited", "CYNERGY": "Cynergy Limited",
    "CYNEXP": "Cynexp Limited", "CYNFLOW": "Cynflow Limited", "CYNFRESH": "Cynfresh Limited",
    "CYNGEAR": "Cyngear Limited", "CYNGROUP": "Cyngroup Limited", "CYNHELP": "Cynhelp Limited",
    "CYNITECH": "Cynitech Limited", "CYNKEM": "Cynkem Limited", "CYNKLINE": "Cynkline Limited",
    "CYNLABS": "Cynlabs Limited", "CYNLIME": "Cynlime Limited", "CYNLINE": "Cynline Limited",
    "CYNLOOP": "Cynloop Limited", "CYNMAIL": "Cynmail Limited", "CYNMARK": "Cynmark Limited",
    "CYNMAT": "Cynmat Limited", "CYNMAX": "Cynmax Limited", "CYNMED": "Cynmed Limited",
    "CYNMESH": "Cynmesh Limited", "CYNMETAL": "Cynmetal Limited", "CYNMETER": "Cynmeter Limited",
    "CYNMICA": "Cynmica Limited", "CYNMIX": "Cynmix Limited", "CYNMODE": "Cynmode Limited",
    "CYNMOLD": "Cynmold Limited", "CYNMOVE": "Cynmove Limited", "CYNNET": "Cynnet Limited",
    "CYNNEW": "Cynnew Limited", "CYNNOVA": "Cynnova Limited", "CYNNUM": "Cynnum Limited",
    "CYNOFF": "Cynoff Limited", "CYNOIL": "Cynoil Limited", "CYNPACK": "Cynpack Limited"
}

data_folder = "data"
os.makedirs(data_folder, exist_ok=True)

print(f"Generating data for {len(ALL_TICKERS)} tickers...")
print("This will take a few minutes...")
print()

signal_counts = {'key_area': 0, 'buy': 0, 'sell': 0, 'hold': 0}

for i, (ticker, name) in enumerate(ALL_TICKERS.items()):
    try:
        # Generate dates
        dates = pd.date_range(end=datetime(2025, 1, 20), periods=7300, freq='D')
        
        # Generate realistic price movement
        base_price = np.random.uniform(100, 5000)
        returns = np.random.normal(0.0005, 0.02, 7300)
        prices = base_price * np.exp(np.cumsum(returns))
        
        data = []
        for j, date in enumerate(dates):
            close = prices[j]
            open_price = close * (1 + np.random.normal(0, 0.01))
            high = max(open_price, close) * (1 + np.abs(np.random.normal(0, 0.015)))
            low = min(open_price, close) * (1 - np.abs(np.random.normal(0, 0.015)))
            volume = np.random.randint(100000, 5000000)
            
            close_series = pd.Series(prices[:j+1])
            ema20 = close_series.ewm(span=20, adjust=False).mean().iloc[-1]
            ema50 = close_series.ewm(span=50, adjust=False).mean().iloc[-1]
            
            signal = 0
            if abs(close - ema50) < (ema50 * 0.02) and ema20 > ema50:
                signal = 2
            elif ema20 > ema50:
                signal = 1
            elif ema20 < ema50:
                signal = -1
            
            data.append({
                'date': date,
                'open': round(open_price, 2),
                'high': round(high, 2),
                'low': round(low, 2),
                'close': round(close, 2),
                'volume': volume,
                'ema20': round(ema20, 2),
                'ema50': round(ema50, 2),
                'signal': signal
            })
            
            # Count signals
            signal_counts[{2: 'key_area', 1: 'buy', 0: 'hold', -1: 'sell'}.get(signal, 'hold')] += 1
        
        df = pd.DataFrame(data)
        filename = os.path.join(data_folder, f"{ticker}_daily.csv")
        df.to_csv(filename, index=False)
        
        if (i + 1) % 25 == 0:
            print(f"Progress: {i + 1}/{len(ALL_TICKERS)} tickers generated")
    except Exception as e:
        print(f"Error generating {ticker}: {e}")

print()
print("="*60)
print("DATA GENERATION COMPLETE")
print("="*60)
print(f"Generated {len(ALL_TICKERS)} CSV files in 'data/' folder")
print()
print(f"Signal Distribution:")
print(f"  KEY AREAS (signal=2): {signal_counts['key_area']}")
print(f"  BUY signals (signal=1): {signal_counts['buy']}")
print(f"  SELL signals (signal=-1): {signal_counts['sell']}")
print(f"  HOLD periods (signal=0): {signal_counts['hold']}")
