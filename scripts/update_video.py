import os
import argparse
from yt_client import get_youtube_client

def update_video_metadata(video_id, title=None, description=None, tags=None, category_id=None):
    yt = get_youtube_client()
    
    # 1. Fetch current video details
    resp = yt.videos().list(
        part='snippet',
        id=video_id
    ).execute()
    
    if not resp.get('items'):
        print(f"Error: Video with ID {video_id} not found.")
        return
        
    snippet = resp['items'][0]['snippet']
    
    if title:
        snippet['title'] = title
    if description:
        snippet['description'] = description
    if tags is not None:
        snippet['tags'] = tags
    if category_id:
        snippet['categoryId'] = category_id
        
    # 2. Update
    update_resp = yt.videos().update(
        part='snippet',
        body={
            'id': video_id,
            'snippet': snippet
        }
    ).execute()
    
    print(f"\n[SUCCESS] Video {video_id} updated successfully!")
    print(f"Updated Title: {update_resp['snippet']['title']}")
    print(f"Tags count   : {len(update_resp['snippet'].get('tags', []))}")
    return update_resp

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Update existing video metadata")
    parser.add_argument("--id", required=True, help="YouTube Video ID")
    parser.add_argument("--title", default=None, help="New title")
    parser.add_argument("--desc", default=None, help="New description")
    parser.add_argument("--tags", default=None, help="New comma-separated tags")
    
    args = parser.parse_args()
    tags_list = [t.strip() for t in args.tags.split(",")] if args.tags else None
    update_video_metadata(args.id, args.title, args.desc, tags_list)
