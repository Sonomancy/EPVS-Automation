import requests
import config
import json

class CliqClient:
    def __init__(self):
        self.access_token = None
        self.base_url = config.ZOHO_CLIQ_API_URL

    def _get_access_token(self):
        """Refreshes and returns the access token."""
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
                self.access_token = data['access_token']
                return self.access_token
            else:
                raise Exception(f"Could not get access token: {data}")
        except Exception as e:
            print(f"Error refreshing token: {e}")
            raise

    def _get_headers(self):
        """Returns headers with valid access token."""
        if not self.access_token:
            self._get_access_token()
        return {
            'Authorization': f'Zoho-oauthtoken {self.access_token}',
            'Content-Type': 'application/json'
        }

    def send_message(self, message_text, channel_name=None):
        """Sends a message to a channel by unique name."""
        target_channel = channel_name or config.TARGET_CHANNEL_NAME
        url = f"{self.base_url}/channelsbyname/{target_channel}/message"
        
        headers = self._get_headers()
        payload = {
            "text": message_text
        }
        
        try:
            print(f"Sending message to channel '{target_channel}'...")
            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status()
            print("Message sent successfully!")
            if response.status_code == 204:
                return {}
            return response.json()
        except Exception as e:
            print(f"Error sending message: {e}")
            if 'response' in locals():
                print(f"Response: {response.text}")
            return None

if __name__ == "__main__":
    client = CliqClient()
    client.send_message("Hello! This is a test message from your EPVS Automation bot to the channel. 📢")
