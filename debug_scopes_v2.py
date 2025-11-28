import requests
import config
import json

def debug_token_scopes():
    print("Debugging Token Scopes...")
    
    url = f"{config.ZOHO_AUTH_URL}/oauth/v2/token"
    params = {
        'refresh_token': config.ZOHO_REFRESH_TOKEN,
        'client_id': config.ZOHO_CLIENT_ID,
        'client_secret': config.ZOHO_CLIENT_SECRET,
        'grant_type': 'refresh_token'
    }
    
    try:
        response = requests.post(url, params=params)
        response.raise_for_status()
        data = response.json()
        
        print(f"Access Token: {data.get('access_token')[:10]}...")
        if 'scope' in data:
            print(f"Scopes: {data['scope']}")
        else:
            print("No 'scope' field in response.")
            
        if 'api_domain' in data:
            print(f"API Domain: {data['api_domain']}")
            
    except Exception as e:
        print(f"Auth failed: {e}")

if __name__ == "__main__":
    debug_token_scopes()
