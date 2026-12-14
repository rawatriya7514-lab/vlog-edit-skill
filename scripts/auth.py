import os
import sys
import socket
orig_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *args, **kwargs: [r for r in orig_getaddrinfo(*args, **kwargs) if r[0] == socket.AF_INET]
import webbrowser
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

CLIENT_SECRET_FILE = os.path.expanduser('~/youtube_manager/client_secret.json')
TOKEN_FILE = os.path.expanduser('~/youtube_manager/token.json')
AUTH_URL_FILE = os.path.expanduser('~/youtube_manager/auth_url.txt')

SCOPES = [
    'https://www.googleapis.com/auth/youtube',
    'https://www.googleapis.com/auth/youtube.upload',
    'https://www.googleapis.com/auth/youtube.force-ssl',
    'https://www.googleapis.com/auth/yt-analytics.readonly',
    'https://www.googleapis.com/auth/yt-analytics-monetary.readonly',
]

class CustomStdout:
    def __init__(self, original_stdout):
        self.original = original_stdout
    def write(self, text):
        if 'http' in text and ('accounts.google.com' in text or 'oauth' in text):
            for part in text.split():
                if part.startswith('http'):
                    with open(AUTH_URL_FILE, 'w') as f:
                        f.write(part.strip())
        self.original.write(text)
        self.original.flush()
    def flush(self):
        self.original.flush()

def main():
    # Register termux-open-url as preferred browser
    if os.path.exists('/data/data/com.termux/files/usr/bin/termux-open-url'):
        webbrowser.register('termux-open', None, webbrowser.GenericBrowser('/data/data/com.termux/files/usr/bin/termux-open-url'), preferred=True)

    flow = InstalledAppFlow.from_client_secrets_file(
        CLIENT_SECRET_FILE,
        scopes=SCOPES
    )

    sys.stdout = CustomStdout(sys.stdout)

    print("Starting authentication server on port 8080...")
    
    # run_local_server will launch the browser and print the authorization prompt
    creds = flow.run_local_server(
        host='localhost',
        port=8080,
        authorization_prompt_message='AUTH_LINK_START\n{url}\nAUTH_LINK_END',
        success_message='Authentication successful! YouTube Manager is connected. You can close this window now.',
        open_browser=True,
        access_type='offline',
        prompt='consent'
    )

    # Save credentials
    with open(TOKEN_FILE, 'w') as token:
        token.write(creds.to_json())
    print("\nSUCCESS: Token saved to", TOKEN_FILE)

    # Test YouTube API
    youtube = build('youtube', 'v3', credentials=creds)
    response = youtube.channels().list(
        part='snippet,statistics',
        mine=True
    ).execute()

    if 'items' in response and len(response['items']) > 0:
        channel = response['items'][0]
        title = channel['snippet']['title']
        subs = channel['statistics'].get('subscriberCount', 'Hidden')
        videos = channel['statistics'].get('videoCount', '0')
        print(f"\nCONNECTED CHANNEL: {title} | Subs: {subs} | Videos: {videos}")
    else:
        print("\nCONNECTED, but no channel found for this Google account.")

if __name__ == '__main__':
    main()
