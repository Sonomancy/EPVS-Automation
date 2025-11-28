import requests
import config
import os
import json

def debug_upload_rule():
    print("Debugging Upload Rule...")
    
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
    
    # 2. Get Folder Info to see its properties
    folder_id = config.TARGET_FOLDER_ID
    print(f"Checking Folder Info for ID: {folder_id}")
    
    url_folder = f"{config.ZOHO_WORKDRIVE_API_URL}/folders/{folder_id}"
    try:
        resp = requests.get(url_folder, headers=headers)
        print(f"Status: {resp.status_code}")
        print(f"Response: {resp.text}")
    except Exception as e:
        print(f"Folder info failed: {e}")

if __name__ == "__main__":
    debug_upload_rule()
