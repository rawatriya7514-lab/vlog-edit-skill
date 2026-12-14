import os
import sys
import argparse
from googleapiclient.http import MediaFileUpload
from yt_client import get_youtube_client

def upload_video(file_path, title, description, tags=None, category_id="22", privacy_status="public", thumbnail_path=None):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Video file not found: {file_path}")
        
    yt = get_youtube_client()
    
    body = {
        'snippet': {
            'title': title,
            'description': description,
            'tags': tags if tags else [],
            'categoryId': category_id
        },
        'status': {
            'privacyStatus': privacy_status,
            'selfDeclaredMadeForKids': False
        }
    }
    
    # 10MB chunk for resumable upload
    media = MediaFileUpload(
        file_path,
        chunksize=10*1024*1024,
        resumable=True
    )
    
    print(f"\n[+] Starting upload for: {file_path}")
    print(f"[+] Title: {title}")
    print(f"[+] Privacy: {privacy_status}")
    
    insert_request = yt.videos().insert(
        part='snippet,status',
        body=body,
        media_body=media
    )
    
    response = None
    while response is None:
        status, response = insert_request.next_chunk()
        if status:
            print(f"Uploading... {int(status.progress() * 100)}%")
            
    video_id = response['id']
    video_url = f"https://youtu.be/{video_id}"
    print(f"\n[SUCCESS] Video uploaded successfully!")
    print(f"[+] Video ID : {video_id}")
    print(f"[+] Video URL: {video_url}")
    
    # Upload thumbnail if provided
    if thumbnail_path and os.path.exists(thumbnail_path):
        print(f"\n[+] Setting thumbnail: {thumbnail_path}")
        yt.thumbnails().set(
            videoId=video_id,
            media_body=MediaFileUpload(thumbnail_path)
        ).execute()
        print("[SUCCESS] Thumbnail uploaded successfully!")
        
    return response

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Upload a video to YouTube")
    parser.add_argument("--file", required=True, help="Path to video file")
    parser.add_argument("--title", required=True, help="Video title")
    parser.add_argument("--desc", default="", help="Video description")
    parser.add_argument("--tags", default="", help="Comma-separated tags")
    parser.add_argument("--privacy", default="public", choices=["public", "private", "unlisted"], help="Privacy status")
    parser.add_argument("--category", default="22", help="Category ID (22=People & Blogs)")
    parser.add_argument("--thumb", default=None, help="Path to thumbnail image")
    
    args = parser.parse_args()
    tags_list = [t.strip() for t in args.tags.split(",") if t.strip()]
    upload_video(args.file, args.title, args.desc, tags_list, args.category, args.privacy, args.thumb)
