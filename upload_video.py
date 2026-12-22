"""Upload a video to your YouTube channel (YouTube Data API v3).

Usage:
  python upload_video.py video.mp4 --metadata output/metadata.json
  python upload_video.py video.mp4 --title "My title" --privacy private

One-time setup:
  1. Create a Google Cloud project, enable "YouTube Data API v3".
  2. Create an OAuth client (Desktop app), download it as
     client_secret.json into this folder.
  3. First run opens a browser to log in to your channel; the token is
     cached in token.json after that.

Honest notes:
  - Default quota is 10,000 units/day; one upload costs ~1,600 units.
  - Uploads from an unverified Google Cloud project are locked to
    private. Publish manually in YouTube Studio, or pass Google's
    API audit. See README.
"""

import argparse
import json
import os
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
CLIENT_SECRET = "client_secret.json"
TOKEN_FILE = "token.json"


def get_youtube_client():
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists(CLIENT_SECRET):
                raise SystemExit(
                    f"Missing {CLIENT_SECRET}. Create an OAuth client in "
                    "Google Cloud Console (YouTube Data API v3 enabled) "
                    "and download it here. See README."
                )
            flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET, SCOPES)
            creds = flow.run_local_server(port=0)
        Path(TOKEN_FILE).write_text(creds.to_json(), encoding="utf-8")
    return build("youtube", "v3", credentials=creds)


def upload(video_path: str, metadata: dict) -> str:
    youtube = get_youtube_client()
    status = {
        "privacyStatus": metadata.get("privacy_status", "private"),
        "selfDeclaredMadeForKids": False,
    }
    if metadata.get("publish_at"):
        # Scheduling requires the video to start private.
        status["privacyStatus"] = "private"
        status["publishAt"] = metadata["publish_at"]

    body = {
        "snippet": {
            "title": metadata["titles"][0][:100],
            "description": metadata.get("description", ""),
            "tags": metadata.get("tags", []),
            "categoryId": metadata.get("category_id", "22"),
        },
        "status": status,
    }
    media = MediaFileUpload(video_path, chunksize=-1, resumable=True)
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)

    response = None
    while response is None:
        progress, response = request.next_chunk()
        if progress:
            print(f"Uploading... {int(progress.progress() * 100)}%")
    video_id = response["id"]
    print(f"Uploaded: https://www.youtube.com/watch?v={video_id}")
    return video_id


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", help="Path to the video file (mp4 etc.)")
    parser.add_argument("--metadata", default="output/metadata.json")
    parser.add_argument("--title", help="Override the title from metadata")
    parser.add_argument(
        "--privacy", choices=["private", "unlisted", "public"], help="Override privacy"
    )
    args = parser.parse_args()

    if not os.path.exists(args.video):
        raise SystemExit(f"Video file not found: {args.video}")
    metadata = json.loads(Path(args.metadata).read_text(encoding="utf-8"))
    if args.title:
        metadata["titles"] = [args.title]
    if args.privacy:
        metadata["privacy_status"] = args.privacy
    upload(args.video, metadata)


if __name__ == "__main__":
    main()
