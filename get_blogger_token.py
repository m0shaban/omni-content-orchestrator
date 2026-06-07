"""
RoboVAI - Blogger OAuth2 Token Generator
=========================================
Gets a fresh refresh_token for Blogger API.

Run: python get_blogger_token.py
"""

import json
import webbrowser
import urllib.parse
import requests

# Load credentials
with open("credentials.json", "r") as f:
    creds = json.load(f)["installed"]

CLIENT_ID = creds["client_id"]
CLIENT_SECRET = creds["client_secret"]
REDIRECT_URI = "urn:ietf:wg:oauth:2.0:oob"
SCOPE = "https://www.googleapis.com/auth/blogger"

def main():
    print("=" * 60)
    print("  RoboVAI - Blogger OAuth2 Token Generator")
    print("=" * 60)
    
    # Build authorization URL (using OOB flow for desktop apps)
    auth_url = (
        "https://accounts.google.com/o/oauth2/auth?"
        f"client_id={CLIENT_ID}"
        f"&redirect_uri={urllib.parse.quote(REDIRECT_URI)}"
        "&response_type=code"
        f"&scope={urllib.parse.quote(SCOPE)}"
        "&access_type=offline"
        "&prompt=consent"
    )
    
    print("\n1. Opening browser for Google authorization...")
    print("   If browser doesn't open, copy this URL and open it manually:\n")
    print(f"   {auth_url}\n")
    
    webbrowser.open(auth_url)
    
    print("2. Sign in with your Google account and click 'Allow'")
    print("3. Google will show you an authorization code.")
    print("   Copy that code and paste it below:\n")
    
    auth_code = input("   Authorization Code: ").strip()
    
    if not auth_code:
        print("\n   No code entered. Exiting.")
        return
    
    print("\n   Exchanging code for tokens...")
    
    # Exchange authorization code for tokens
    token_response = requests.post(
        "https://oauth2.googleapis.com/token",
        data={
            "code": auth_code,
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "redirect_uri": REDIRECT_URI,
            "grant_type": "authorization_code",
        }
    )
    
    if token_response.status_code != 200:
        print(f"\n   Token exchange failed: {token_response.text}")
        # Try with http://localhost as redirect_uri
        print("\n   Retrying with redirect_uri=http://localhost ...")
        token_response = requests.post(
            "https://oauth2.googleapis.com/token",
            data={
                "code": auth_code,
                "client_id": CLIENT_ID,
                "client_secret": CLIENT_SECRET,
                "redirect_uri": "http://localhost",
                "grant_type": "authorization_code",
            }
        )
        if token_response.status_code != 200:
            print(f"\n   Still failed: {token_response.text}")
            return
    
    tokens = token_response.json()
    access_token = tokens.get("access_token")
    refresh_token = tokens.get("refresh_token")
    
    print("\n" + "=" * 60)
    print("  SUCCESS! Tokens Retrieved")
    print("=" * 60)
    
    if refresh_token:
        print(f"\n   Refresh Token:\n   {refresh_token}\n")
        
        # Save to file
        with open("blogger_tokens.json", "w") as f:
            json.dump({
                "access_token": access_token,
                "refresh_token": refresh_token,
            }, f, indent=2)
        
        print("   Saved to: blogger_tokens.json")
        print("\n   Next: Give me the refresh_token and I'll update the n8n workflow!")
    else:
        print(f"\n   Access Token (short-lived):\n   {access_token}")
        print("\n   WARNING: No refresh_token returned.")
        print("   Go to https://myaccount.google.com/permissions")
        print("   Revoke 'robovai-blogger' access, then run this script again.")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
