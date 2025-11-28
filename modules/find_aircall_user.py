import requests
import base64
import sys
import os

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

def find_user(name_query):
    api_id = config.AIRCALL_API_ID
    api_token = config.AIRCALL_API_TOKEN
    base_url = "https://api.aircall.io/v1"
    
    auth_str = f"{api_id}:{api_token}"
    encoded_auth = base64.b64encode(auth_str.encode()).decode()
    headers = {
        'Authorization': f'Basic {encoded_auth}',
        'Content-Type': 'application/json'
    }
    
    print(f"Searching for user '{name_query}'...")
    
    # List users (pagination might be needed for large teams, but let's try first page)
    url = f"{base_url}/users"
    params = {'per_page': 50}
    
    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        data = response.json()
        
        users = data.get('users', [])
        for user in users:
            if name_query.lower() in user['name'].lower():
                print(f"Found User: {user['name']} (ID: {user['id']})")
                return user['id']
        
        print("User not found in the first 50 users.")
        return None

    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    find_user("Karen Turnbull")
