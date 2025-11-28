import requests
import base64
import sys
import os

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

class AircallClient:
    def __init__(self):
        self.api_id = config.AIRCALL_API_ID
        self.api_token = config.AIRCALL_API_TOKEN
        self.base_url = "https://api.aircall.io/v1"
        self.tag_name = config.AIRCALL_TAG_NAME

    def _get_headers(self):
        """Constructs Basic Auth headers."""
        auth_str = f"{self.api_id}:{self.api_token}"
        encoded_auth = base64.b64encode(auth_str.encode()).decode()
        return {
            'Authorization': f'Basic {encoded_auth}',
            'Content-Type': 'application/json'
        }

    def get_compliance_calls(self, limit=5):
        """
        Fetches calls for a specific user (Karen Turnbull).
        """
        url = f"{self.base_url}/calls"
        headers = self._get_headers()
        params = {
            'order': 'desc',
            'per_page': 50,
            'user_id': config.AIRCALL_USER_ID
        }
        
        print(f"Fetching calls for User ID {config.AIRCALL_USER_ID}...")
        try:
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            data = response.json()
            
            calls = data.get('calls', [])
            compliance_calls = []
            
            print(f"Scanned {len(calls)} recent calls for user.")
            
            for call in calls:
                # For now, we accept all calls from this user, or we could still check for tags if needed.
                # Let's just return the calls for now to verify we get data.
                
                tags = call.get('tags', [])
                tag_names = [t['name'] for t in tags]

                call_info = {
                    'id': call.get('id'),
                    'started_at': call.get('started_at'),
                    'raw_digits': call.get('raw_digits'),
                    'recording_url': call.get('recording'),
                    'direction': call.get('direction'),
                    'duration': call.get('duration'),
                    'tags': tag_names
                }
                compliance_calls.append(call_info)
                
                if len(compliance_calls) >= limit:
                    break
            
            print(f"Found {len(compliance_calls)} calls for user.")
            return compliance_calls

        except Exception as e:
            print(f"Error fetching calls: {e}")
            return []

if __name__ == "__main__":
    client = AircallClient()
    calls = client.get_compliance_calls()
    for c in calls:
        print(f"Found Call: {c['id']} | {c['raw_digits']} | Recording: {c['recording_url']}")
