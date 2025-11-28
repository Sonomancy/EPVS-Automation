import requests
import config
import os
import json

class WorkDriveClient:
    def __init__(self):
        self.access_token = None
        self.base_url = config.ZOHO_WORKDRIVE_API_URL
        self.team_id = None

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
            # Try to fetch team ID once after getting token
            if not self.team_id:
                self._fetch_team_id()
                
        headers = {
            'Authorization': f'Zoho-oauthtoken {self.access_token}'
        }
        if self.team_id:
            headers['X-WorkDrive-Team-ID'] = self.team_id
        return headers

    def _fetch_team_id(self):
        """Fetches user info to get Team ID."""
        url = f"{self.base_url}/users/me"
        # Use basic headers without team ID to avoid recursion
        headers = {'Authorization': f'Zoho-oauthtoken {self.access_token}'}
        try:
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                data = response.json()
                attributes = data.get('data', {}).get('attributes', {})
                self.team_id = attributes.get('preferred_team_id')
                print(f"Set Team ID to: {self.team_id}")
        except Exception as e:
            print(f"Error fetching Team ID: {e}")

    def find_folder_id(self, folder_name):
        """Searches for a folder by name in Team Folders and Private Space."""
        headers = self._get_headers()
        
        # 1. Check Team Folders
        print("Checking Team Folders...")
        try:
            url = f"{self.base_url}/users/me/teamfolders"
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                data = response.json()
                for folder in data.get('data', []):
                    if folder['attributes']['name'] == folder_name:
                        print(f"Found '{folder_name}' in Team Folders.")
                        return folder['id']
            else:
                print(f"Team Folders list failed: {response.status_code} {response.text}")
        except Exception as e:
            print(f"Error checking Team Folders: {e}")

        # 2. Check Private Space (My Folders)
        print("Checking Private Space (My Folders)...")
        try:
            # First get Private Space ID (usually the root folder for the user)
            # Or we can list files in the root of private space
            # The API structure for Private Space is usually /users/me/privatespace -> returns the folder ID of the root
            
            ps_url = f"{self.base_url}/users/me/privatespace"
            ps_resp = requests.get(ps_url, headers=headers)
            if ps_resp.status_code == 200:
                ps_data = ps_resp.json()
                root_folder_id = ps_data['data']['id']
                
                # Now list files/folders in the root folder
                files_url = f"{self.base_url}/files/{root_folder_id}/files"
                files_resp = requests.get(files_url, headers=headers)
                if files_resp.status_code == 200:
                    files_data = files_resp.json()
                    for item in files_data.get('data', []):
                        if item['attributes']['name'] == folder_name and item['attributes']['is_folder']:
                            print(f"Found '{folder_name}' in Private Space.")
                            return item['id']
                else:
                    print(f"Listing Private Space files failed: {files_resp.status_code}")
            else:
                print(f"Private Space info failed: {ps_resp.status_code}")
                
        except Exception as e:
            print(f"Error checking Private Space: {e}")

        print(f"Folder '{folder_name}' not found.")
        return None

    def upload_file(self, file_path, parent_id):
        """Uploads a file to the specified parent folder ID."""
        if not os.path.exists(file_path):
            print(f"File not found: {file_path}")
            return None

        filename = os.path.basename(file_path)
        # Correct endpoint for WorkDrive API v1 file upload
        url = f"{self.base_url}/upload"
        
        headers = self._get_headers()
        # Remove Content-Type so requests can set it for multipart/form-data
        if 'Content-Type' in headers:
            del headers['Content-Type']
            
        files = {
            'content': (filename, open(file_path, 'rb'))
        }
        
        # Payload must include parent_id and override-name-exist
        data = {
            'parent_id': parent_id,
            'override-name-exist': 'true'
        }
        
        try:
            response = requests.post(url, headers=headers, files=files, data=data)
            response.raise_for_status()
            result = response.json()
            print(f"File '{filename}' uploaded successfully!")
            return result
        except Exception as e:
            print(f"Error uploading file: {e}")
            if 'response' in locals():
                print(f"Response: {response.text}")
            return None

if __name__ == "__main__":
    # Test the client
    client = WorkDriveClient()
    folder_id = config.TARGET_FOLDER_ID
    print(f"Using Configured Folder ID: {folder_id}")
    
    if folder_id:
        # Create a dummy file to upload
        dummy_file = "test_upload.txt"
        with open(dummy_file, "w") as f:
            f.write("This is a test file uploaded via Python.")
            
        print(f"Uploading {dummy_file}...")
        client.upload_file(dummy_file, folder_id)
        
        # Clean up
        if os.path.exists(dummy_file):
            os.remove(dummy_file)
    else:
        print("No Target Folder ID configured.")
