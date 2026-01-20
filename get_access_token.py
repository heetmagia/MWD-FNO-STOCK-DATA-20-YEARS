"""
Upstox OAuth Token Generator
Run this script to get a valid access token
"""

import requests
import webbrowser
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

# Configuration
API_KEY = "3207cbd1-e5e0-4e9b-9059-98c383c43830"
API_SECRET = "tc9y4ys42r"
REDIRECT_URI = "http://localhost:8000"

# Global variable to store the code
auth_code = None
server = None


class AuthHandler(BaseHTTPRequestHandler):
    """Handler for OAuth redirect"""
    
    def do_GET(self):
        global auth_code
        
        # Parse the redirect URL
        query_components = parse_qs(urlparse(self.path).query)
        
        if 'code' in query_components:
            auth_code = query_components['code'][0]
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(b"""
                <html>
                <head><title>Authorization Successful</title></head>
                <body>
                <h1>Authorization Successful!</h1>
                <p>You can close this window and return to the terminal.</p>
                </body>
                </html>
            """)
        else:
            self.send_response(400)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(b"<html><body><h1>Authorization Failed</h1></body></html>")
    
    def log_message(self, format, *args):
        # Suppress default logging
        pass


def get_access_token():
    """Get access token from Upstox"""
    global auth_code, server
    
    print("=" * 70)
    print("UPSTOX OAUTH TOKEN GENERATOR")
    print("=" * 70)
    print()
    
    # Step 1: Open authorization URL
    auth_url = f"https://api.upstox.com/v2/login/authorization/dialog?response_type=code&client_id={API_KEY}&redirect_uri={REDIRECT_URI}"
    
    print("Step 1: Opening browser for authorization...")
    print(f"Auth URL: {auth_url}")
    print()
    
    # Start local server to catch redirect
    server = HTTPServer(('localhost', 8000), AuthHandler)
    print("Step 2: Waiting for authorization callback on http://localhost:8000")
    print()
    
    # Open browser
    webbrowser.open(auth_url)
    
    # Wait for callback (timeout after 60 seconds)
    server.timeout = 60
    while auth_code is None:
        server.handle_request()
    
    server.server_close()
    
    if auth_code is None:
        print("❌ Authorization timeout or failed")
        return None
    
    print(f"✓ Authorization code received: {auth_code}")
    print()
    
    # Step 2: Exchange code for access token
    print("Step 3: Exchanging authorization code for access token...")
    
    token_url = "https://api.upstox.com/v2/login/authorization/token"
    
    data = {
        "code": auth_code,
        "client_id": API_KEY,
        "client_secret": API_SECRET,
        "redirect_uri": REDIRECT_URI,
        "grant_type": "authorization_code"
    }
    
    try:
        response = requests.post(token_url, data=data)
        response.raise_for_status()
        
        token_data = response.json()
        
        if 'access_token' in token_data:
            access_token = token_data['access_token']
            
            print("✓ Access token obtained successfully!")
            print()
            print("=" * 70)
            print("YOUR ACCESS TOKEN:")
            print("=" * 70)
            print(access_token)
            print("=" * 70)
            print()
            
            # Save token to file
            with open("access_token.txt", "w") as f:
                f.write(access_token)
            
            print(f"✓ Token saved to: access_token.txt")
            print()
            print("Next steps:")
            print("1. Copy the access token above")
            print("2. Update the ACCESS_TOKEN variable in strategy_fetcher.py")
            print("3. Run: python strategy_fetcher.py")
            print()
            
            return access_token
        else:
            print(f"❌ Error: {token_data}")
            return None
            
    except Exception as e:
        print(f"❌ Error exchanging token: {str(e)}")
        return None


if __name__ == "__main__":
    get_access_token()
