import os
import socket
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

socket.setdefaulttimeout(45)

TOKEN_FILE = os.path.expanduser('~/youtube_manager/token.json')
CLIENT_SECRET_FILE = os.path.expanduser('~/youtube_manager/client_secret.json')

SCOPES = [
    'https://www.googleapis.com/auth/youtube',
    'https://www.googleapis.com/auth/youtube.upload',
    'https://www.googleapis.com/auth/youtube.force-ssl',
    'https://www.googleapis.com/auth/yt-analytics.readonly',
    'https://www.googleapis.com/auth/yt-analytics-monetary.readonly',
]

def get_youtube_client():
    if not os.path.exists(TOKEN_FILE):
        raise FileNotFoundError(f"Token file not found at {TOKEN_FILE}. Run auth.py first.")
    
    creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
        with open(TOKEN_FILE, 'w') as f:
            f.write(creds.to_json())
            
    return build('youtube', 'v3', credentials=creds)
