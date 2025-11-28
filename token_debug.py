import requests
import config

def debug_tokens():
    print(f"Client ID: {config.ZOHO_CLIENT_ID}")
    # Don't print secret
    print(f"Token (first 10 chars): {config.ZOHO_REFRESH_TOKEN[:10]}...")

    url = f"{config.ZOHO_AUTH_URL}/oauth/v2/token"
    
    # 1. Try as Refresh Token (what we already did, but just to see full output if needed)
    print("\n1. Testing as Refresh Token...")
    params_refresh = {
        'refresh_token': config.ZOHO_REFRESH_TOKEN,
        'client_id': config.ZOHO_CLIENT_ID,
        'client_secret': config.ZOHO_CLIENT_SECRET,
        'grant_type': 'refresh_token'
    }
    try:
        resp = requests.post(url, params=params_refresh)
        print(f"Status: {resp.status_code}")
        print(f"Response: {resp.json()}")
    except Exception as e:
        print(f"Error: {e}")

    # 2. Try as Authorization Code (Self Client style - no redirect_uri)
    print("\n2. Testing as Authorization Code (Self Client)...")
    params_code = {
        'code': config.ZOHO_REFRESH_TOKEN,
        'client_id': config.ZOHO_CLIENT_ID,
        'client_secret': config.ZOHO_CLIENT_SECRET,
        'grant_type': 'authorization_code'
    }
    try:
        resp = requests.post(url, params=params_code)
        print(f"Status: {resp.status_code}")
        print(f"Response: {resp.json()}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    debug_tokens()
