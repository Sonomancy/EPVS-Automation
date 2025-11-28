import requests
import sys
import os

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

class EPVSClient:
    def __init__(self):
        self.base_url = config.EPVS_API_URL
        self.token = config.EPVS_API_TOKEN

    def _get_headers(self):
        return {
            'Authorization': f'Bearer {self.token}',
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }

    def get_validations(self):
        """
        Fetches user info to test connectivity.
        """
        url = f"{self.base_url}/user" # Try /user endpoint for auth check
        headers = self._get_headers()
        
        print(f"Connecting to EPVS API ({url})...")
        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            data = response.json()
            print("Successfully connected to EPVS!")
            return data
        except Exception as e:
            print(f"Error connecting to EPVS: {e}")
            if 'response' in locals():
                print(f"Response Status: {response.status_code}")
                print(f"Response Body: {response.text}")
            return None

if __name__ == "__main__":
    client = EPVSClient()
    if not config.EPVS_API_TOKEN:
        print("Error: EPVS_API_TOKEN is missing in config.py")
    else:
        client.get_validations()
