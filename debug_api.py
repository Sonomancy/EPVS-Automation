import requests
import config
import sys

def debug_api_calls():
    print("Debugging API Calls...")
    
    # 1. Get Access Token and print FULL response to see "api_domain"
    url = f"{config.ZOHO_AUTH_URL}/oauth/v2/token"
    params = {
        'refresh_token': config.ZOHO_REFRESH_TOKEN,
        'client_id': config.ZOHO_CLIENT_ID,
        'client_secret': config.ZOHO_CLIENT_SECRET,
        'grant_type': 'refresh_token'
    }
    
    access_token = None
    try:
        response = requests.post(url, params=params)
        response.raise_for_status()
        data = response.json()
        print(f"Token Response Keys: {list(data.keys())}")
        if 'scope' in data:
            print(f"Scopes: {data['scope']}")
        if 'api_domain' in data:
            print(f"API Domain: {data['api_domain']}")
        
        access_token = data.get('access_token')
        print("Successfully obtained Access Token.")
    except Exception as e:
        print(f"Failed to get access token: {e}")
        return

    headers = {
        'Authorization': f'Zoho-oauthtoken {access_token}'
    }

    # 2. Test Cliq (US vs EU)
    print("\n--- Testing Cliq ---")
    cliq_urls = [
        "https://cliq.zoho.com/api/v2/users/me",
        "https://cliq.zoho.eu/api/v2/users/me",
        "https://cliq.zoho.in/api/v2/users/me",
        "https://cliq.zoho.com.au/api/v2/users/me"
    ]
    
    for url in cliq_urls:
        try:
            print(f"Trying: {url}")
            resp = requests.get(url, headers=headers)
            print(f"Status: {resp.status_code}")
            if resp.status_code == 200:
                print("SUCCESS! Found correct region.")
                print(f"Response: {resp.json()}")
                break
            else:
                print(f"Error: {resp.text[:100]}...")
        except Exception as e:
            print(f"Exception: {e}")

    # 3. Test WorkDrive (US vs EU)
    print("\n--- Testing WorkDrive ---")
    wd_urls = [
        "https://www.zohoapis.com/workdrive/api/v1/users/me/teamfolders",
        "https://www.zohoapis.eu/workdrive/api/v1/users/me/teamfolders",
        "https://www.zohoapis.in/workdrive/api/v1/users/me/teamfolders",
        "https://www.zohoapis.com.au/workdrive/api/v1/users/me/teamfolders"
    ]
    
    for url in wd_urls:
        try:
            print(f"Trying: {url}")
            resp = requests.get(url, headers=headers)
            print(f"Status: {resp.status_code}")
            if resp.status_code == 200:
                print("SUCCESS! Found correct region.")
                break
            else:
                print(f"Error: {resp.text[:100]}...")
        except Exception as e:
            print(f"Exception: {e}")

if __name__ == "__main__":
    with open("debug_output.log", "w", encoding="utf-8") as f:
        sys.stdout = f
        debug_api_calls()
