import requests
import config
import sys

def get_access_token():
    """Exchanges the refresh token for a short-lived access token."""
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
        
        if 'access_token' in data:
            print("Successfully obtained Access Token.")
            return data['access_token']
        else:
            print(f"Error in response: {data}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"HTTP Request failed: {e}")
        return None

def check_workdrive_connection(access_token):
    """Checks WorkDrive connectivity by fetching user details."""
    print("\n--- Testing WorkDrive Connectivity ---")
    
    url = f"{config.ZOHO_WORKDRIVE_API_URL}/users/me"
    headers = {
        'Authorization': f'Zoho-oauthtoken {access_token}'
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        user_attr = data.get('data', {}).get('attributes', {})
        print(f"Successfully connected to WorkDrive!")
        print(f"User: {user_attr.get('display_name')} ({user_attr.get('email_id')})")
            
    except requests.exceptions.RequestException as e:
        print(f"WorkDrive test failed: {e}")
        if response.status_code == 401:
            print("Tip: Check if you have the 'WorkDrive.Files.READ' scope.")

def check_cliq_connection(access_token):
    """Checks Cliq connectivity."""
    print("\n--- Testing Cliq Connectivity ---")
    
    url = f"{config.ZOHO_CLIQ_API_URL}/users/me"
    headers = {
        'Authorization': f'Zoho-oauthtoken {access_token}'
    }
    
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            user_data = response.json()
            print(f"Successfully connected to Cliq!")
            print(f"User: {user_data.get('first_name')} {user_data.get('last_name')}")
        elif response.status_code == 400:
            print("Connected to Cliq API, but received '400 Bad Request'.")
            print("This often means the user has not set up their Cliq account or profile yet.")
            print("Action: Please log in to https://cliq.zoho.com once to initialize your account.")
        else:
            print(f"Cliq test failed with status: {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.RequestException as e:
        print(f"Cliq connection error: {e}")

if __name__ == "__main__":
    if config.ZOHO_CLIENT_ID == "YOUR_CLIENT_ID":
        print("Please update config.py with your Zoho Credentials first!")
        sys.exit(1)

    token = get_access_token()
    if token:
        check_cliq_connection(token)
        check_workdrive_connection(token)
