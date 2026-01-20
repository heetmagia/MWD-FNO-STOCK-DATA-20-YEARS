"""
Quick Strategy Runner - Gets token and runs the strategy
"""

import subprocess
import sys
import json
import time

def run_command(cmd):
    """Run a shell command"""
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        return result.stdout, result.stderr, result.returncode
    except Exception as e:
        return "", str(e), 1

def main():
    print("="*70)
    print("UPSTOX TRADING STRATEGY DATA FETCHER")
    print("="*70)
    print()
    
    # Check if access token exists
    try:
        with open("access_token.txt", "r") as f:
            token = f.read().strip()
            if token:
                print(f"✓ Found existing access token in access_token.txt")
                print()
    except:
        print("⚠ access_token.txt not found")
        print()
        print("INSTRUCTIONS TO GET ACCESS TOKEN:")
        print("1. Go to: https://api.upstox.com/v2/login/authorization/dialog")
        print("   Add parameters:")
        print("   - response_type=code")
        print("   - client_id=3207cbd1-e5e0-4e9b-9059-98c383c43830")
        print("   - redirect_uri=http://localhost:8000")
        print()
        print("2. After login, you'll get a code in the URL")
        print("3. Create a file 'access_token.txt' with your access token")
        print()
        return
    
    # Update the strategy_fetcher with token
    try:
        with open("strategy_fetcher.py", "r") as f:
            content = f.read()
        
        content = content.replace('ACCESS_TOKEN = "YOUR_ACCESS_TOKEN_HERE"', 
                                  f'ACCESS_TOKEN = "{token}"')
        
        with open("strategy_fetcher.py", "w") as f:
            f.write(content)
        
        print("✓ Updated strategy_fetcher.py with access token")
        print()
    except Exception as e:
        print(f"✗ Error updating access token: {e}")
        return
    
    # Run the strategy fetcher
    print("Starting data fetch...")
    print("This will take 15-30 minutes for 208 tickers...")
    print()
    
    stdout, stderr, code = run_command("python strategy_fetcher.py")
    
    print(stdout)
    if stderr:
        print("ERRORS:", stderr)
    
    if code == 0:
        print()
        print("✓ Data fetch completed successfully!")
        print()
        print("Generated CSV files in 'data/' folder")
        print()
        print("Next steps:")
        print("1. Generate signal summary report: python signal_summary_report.py")
        print("2. Generate candlestick charts: python candlestick_charts.py")
    else:
        print()
        print(f"✗ Strategy fetcher failed with code {code}")

if __name__ == "__main__":
    main()
