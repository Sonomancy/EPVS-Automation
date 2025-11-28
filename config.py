import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Zoho Credentials
ZOHO_CLIENT_ID = os.getenv("ZOHO_CLIENT_ID")
ZOHO_CLIENT_SECRET = os.getenv("ZOHO_CLIENT_SECRET")
ZOHO_REFRESH_TOKEN = os.getenv("ZOHO_REFRESH_TOKEN")

# API Endpoints
ZOHO_AUTH_URL = "https://accounts.zoho.com"
ZOHO_CLIQ_API_URL = "https://cliq.zoho.com/api/v2"
ZOHO_WORKDRIVE_API_URL = "https://www.zohoapis.com/workdrive/api/v1"

# Configuration
TARGET_FOLDER_ID = "vr591cf2234203c4d4e0487741e2af93ca7cd"
TARGET_CHANNEL_NAME = "epvsnotifications"
TARGET_USER_EMAIL = "campbell.duffy@lime.online"

# Aircall Credentials
AIRCALL_API_ID = os.getenv("AIRCALL_API_ID")
AIRCALL_API_TOKEN = os.getenv("AIRCALL_API_TOKEN")
AIRCALL_TAG_NAME = "Compliance Complete"
AIRCALL_USER_ID = 1550627 # Karen Turnbull

# EPVS Credentials
EPVS_API_URL = "https://validationhub.co.uk/api/v1"
EPVS_API_TOKEN = os.getenv("EPVS_API_TOKEN")

# HIES Credentials
HIES_URL = "https://installerhub.co.uk/login/"
HIES_USERNAME = os.getenv("HIES_USERNAME")
HIES_PASSWORD = os.getenv("HIES_PASSWORD")

