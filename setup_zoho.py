import requests
import config
import os

def update_config_file(new_refresh_token):
    """Updates the config.py file with the new refresh token."""
    try:
        with open('config.py', 'r') as f:
            lines = f.readlines()
        
        with open('config.py', 'w') as f:
            for line in lines:
                if line.strip().startswith('ZOHO_REFRESH_TOKEN'):
                    f.write(f'ZOHO_REFRESH_TOKEN = "{new_refresh_token}"\n')
                else:
                    f.write(line)
        print("Successfully updated config.py with the new Refresh Token.")
    except Exception as e:
        print(f"Failed to update config.py: {e}")

def main():
    print("Checking Zoho Configuration...")
    
    # We know it's an Auth Code now, so let's try to exchange it directly.
    url = f"{config.ZOHO_AUTH_URL}/oauth/v2/token"
    
    print("\nAttempting to exchange current token as an Authorization Code...")
    params_code = {
        'code': config.ZOHO_REFRESH_TOKEN,
        'client_id': config.ZOHO_CLIENT_ID,
        'client_secret': config.ZOHO_CLIENT_SECRET,
        'grant_type': 'authorization_code'
    }
    
    try:
        resp_code = requests.post(url, params=params_code)
        data_code = resp_code.json()
        
        if 'refresh_token' in data_code:
            print("Success! Exchanged Authorization Code for Refresh Token.")
            new_refresh_token = data_code['refresh_token']
            print(f"New Refresh Token: {new_refresh_token[:10]}...")
            update_config_file(new_refresh_token)
        elif 'access_token' in data_code:
            print("Got Access Token but NO Refresh Token.")
            print("This usually happens if the Auth Code was generated without 'offline' access or if a Refresh Token was already generated for this app/user pair.")
            print(f"Response: {data_code}")
        else:
            print(f"Failed to exchange code. Error: {data_code.get('error')}")
            print(f"Full Response: {data_code}")
            
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
