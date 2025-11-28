import requests
import config
import json

def debug_cliq_scopes():
    print("Debugging Cliq Scopes...")
    
    # 1. Get Access Token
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
        access_token = response.json().get('access_token')
    except Exception as e:
        print(f"Auth failed: {e}")
        return

    headers = {
        'Authorization': f'Zoho-oauthtoken {access_token}'
    }

    # 2. Try to list Chats
    print("\n--- Testing List Chats ---")
    try:
        resp = requests.get(f"{config.ZOHO_CLIQ_API_URL}/chats", headers=headers)
        print(f"Status: {resp.status_code}")
        print(f"Response: {resp.text[:200]}...")
    except Exception as e:
        print(f"List Chats failed: {e}")

    # 3. Try to list Channels
    print("\n--- Testing List Channels ---")
    try:
        resp = requests.get(f"{config.ZOHO_CLIQ_API_URL}/channels", headers=headers)
        print(f"Status: {resp.status_code}")
        print(f"Response: {resp.text[:200]}...")
    except Exception as e:
        print(f"List Channels failed: {e}")

if __name__ == "__main__":
    debug_cliq_scopes()
