import requests
import config
import sys

def debug_v2():
    print("Debugging Connectivity V2...")
    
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
        data = response.json()
        access_token = data.get('access_token')
        print("Successfully obtained Access Token.")
    except Exception as e:
        print(f"Failed to get access token: {e}")
        return

    headers = {
        'Authorization': f'Zoho-oauthtoken {access_token}'
    }

    # 2. Test WorkDrive User Info (Simpler than TeamFolders)
    print("\n--- Testing WorkDrive User Info ---")
    wd_url = f"{config.ZOHO_WORKDRIVE_API_URL}/users/me"
    try:
        print(f"GET {wd_url}")
        resp = requests.get(wd_url, headers=headers)
        print(f"Status: {resp.status_code}")
        print(f"Response: {resp.text}")
    except Exception as e:
        print(f"WorkDrive Error: {e}")

    # 3. Test Cliq User Info again (Just to be sure)
    print("\n--- Testing Cliq User Info ---")
    cliq_url = f"{config.ZOHO_CLIQ_API_URL}/users/me"
    try:
        print(f"GET {cliq_url}")
        resp = requests.get(cliq_url, headers=headers)
        print(f"Status: {resp.status_code}")
        print(f"Response: {resp.text}")
    except Exception as e:
        print(f"Cliq Error: {e}")

if __name__ == "__main__":
    with open("debug_v2.log", "w", encoding="utf-8") as f:
        sys.stdout = f
        debug_v2()
