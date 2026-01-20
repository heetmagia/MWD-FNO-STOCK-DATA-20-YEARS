"""
Quick Start Script
Automated setup and execution pipeline
"""

import os
import sys
import subprocess
from pathlib import Path


def check_dependencies():
    """Check if required packages are installed"""
    print("\n" + "=" * 70)
    print("CHECKING DEPENDENCIES")
    print("=" * 70)
    
    required_packages = ['pandas', 'numpy', 'requests']
    missing = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} (MISSING)")
            missing.append(package)
    
    if missing:
        print(f"\nInstalling missing packages: {', '.join(missing)}")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        print("✓ All dependencies installed")
    
    return len(missing) == 0


def create_directories():
    """Create necessary directories"""
    print("\n" + "=" * 70)
    print("CREATING DIRECTORIES")
    print("=" * 70)
    
    directories = [
        'strategy_data',
        'strategy_data/reports',
        'logs'
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✓ {directory}")


def check_access_token():
    """Check if access token is configured"""
    print("\n" + "=" * 70)
    print("CHECKING ACCESS TOKEN")
    print("=" * 70)
    
    # Check if token file exists
    if os.path.exists('access_token.txt'):
        with open('access_token.txt', 'r') as f:
            token = f.read().strip()
        if token:
            print("✓ Access token found in access_token.txt")
            return token
    
    # Check config file
    try:
        from config import UPSTOX_CONFIG
        if UPSTOX_CONFIG['access_token'] != 'YOUR_ACCESS_TOKEN_HERE':
            print("✓ Access token found in config.py")
            return UPSTOX_CONFIG['access_token']
    except:
        pass
    
    print("✗ No access token configured")
    print("\nTo get an access token:")
    print("1. Run: python get_access_token.py")
    print("2. Complete the authorization in your browser")
    print("3. Copy the token and update config.py")
    
    return None


def main():
    """Main setup function"""
    
    print("\n" + "=" * 70)
    print("UPSTOX TRADING STRATEGY - QUICK START")
    print("=" * 70)
    
    # Step 1: Check dependencies
    if not check_dependencies():
        print("\n❌ Failed to install dependencies")
        return False
    
    # Step 2: Create directories
    create_directories()
    
    # Step 3: Check access token
    access_token = check_access_token()
    
    # Step 4: Display next steps
    print("\n" + "=" * 70)
    print("NEXT STEPS")
    print("=" * 70)
    
    if not access_token:
        print("""
1. Get OAuth Access Token:
   python get_access_token.py

2. Update ACCESS_TOKEN in strategy_fetcher.py with the token from step 1

3. Fetch historical data:
   python strategy_fetcher.py

4. Analyze results:
   python strategy_analyzer.py
        """)
    else:
        print(f"""
Access token is configured! You can now:

1. Fetch historical data:
   python strategy_fetcher.py

2. Analyze results:
   python strategy_analyzer.py

3. (Optional) Customize settings in config.py
        """)
    
    print("=" * 70)
    print("\nFor more information, see README.md")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
