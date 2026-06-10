import os
import json
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from config import VOL_PATHS, CHANNEL_CONFIG

# SCOPES required to write to YouTube Studio
SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

def generate_seo_metadata(script_title: str) -> dict:
    """
    Crafts ultra-optimized YouTube titles, descriptions, and tag arrays
    designed specifically for high click-through rates (CTR) and search engine optimization.
    """
    # Create catchy psychological curiosity-loop titles
    titles = [
        f"STOI-CISM: {script_title} (Mental Models)",
        f"Why You Need to Stop Reacting | Marcus Aurelius on Silence",
        f"The Art of Being Unshakeable — Ancient Stoicism Explained"
    ]
    
    # Structure descriptions with absolute monetization hooks
    description = f"""
{script_title} - Ancient Stoic Wisdom Explained for Modern Minds.

In today's fast-paced world, staying focused and emotionally calm feels impossible. Today's episode unpacks how ancient emperor Marcus Aurelius mastered voluntary discomfort, reclaimed his focus, and built ultimate mental resilience.

🔥 ACCESS THE STOIC OPERATING SYSTEM (Notion Planner):
https://yourstore.gumroad.com/l/stoic-operating-system (95% Margin Digital Product)

📚 RECOMMENDED BOOKS FOR STOIC MASTERY:
- 'Meditations' by Marcus Aurelius: https://amzn.to/stoic-meditations
- 'Letters from a Stoic' by Seneca: https://amzn.to/stoic-letters

Timestamps:
0:00 - The Constant Noise of Modern Life
2:15 - The War Tent of Marcus Aurelius
4:30 - The Dichotomy of Control
6:45 - The Practice of Voluntary Discomfort
9:00 - Mastering Your Own Soul

Stay Stoic. Subscribe to {CHANNEL_CONFIG["name"]} for weekly mental models.

#philosophy #stoicism #marcusaurelius #mentalmodels #selfimprovement #mindset
"""
    
    tags = ["stoicism", "philosophy", "marcus aurelius", "seneca", "epictetus", "mental models", "self improvement", "productivity", "focus", "stoic philosophy", "ancient history"]
    
    return {
        "title": titles[0],
        "description": description,
        "tags": tags
    }

def get_authenticated_service():
    """
    Loads, validates, and automatically refreshes OAuth2 credentials for YouTube API.
    """
    creds = None
    token_path = VOL_PATHS["auth_tokens"]
    
    if os.path.exists(token_path):
        with open(token_path, "r") as token_file:
            creds_data = json.load(token_file)
            creds = Credentials.from_authorized_user_info(creds_data, SCOPES)
            
    # If there are no valid credentials available, let the user authenticate
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
            # Save the refreshed credentials back to volume
            with open(token_path, "w") as token_file:
                token_file.write(creds.to_json())
        else:
            print("YouTube OAuth2 credentials missing. Please set up 'oauth_tokens.json' inside the Modal shared volume.")
            return None
            
    return build("youtube", "v3", credentials=creds)

def publish_video_to_youtube():
    """
    Uploads the master MP4 to YouTube Studio and stores upload metadata.
    """
    print("Initiating YouTube Auto-Publisher...")
    
    video_path = VOL_PATHS["output_video"]
    if not os.path.exists(video_path):
        raise FileNotFoundError(f"Master output video file not found at: {video_path}")
        
    # Read the script details to build matching metadata
    if os.path.exists(VOL_PATHS["script"]):
        with open(VOL_PATHS["script"], "r") as f:
            script = json.load(f)
            script_title = script.get("title", "Silence is Power")
    else:
        script_title = "Silence is Power"
        
    seo = generate_seo_metadata(script_title)
    
    # Save SEO meta package to volume for developer review
    with open(VOL_PATHS["metadata"], "w") as f:
        json.dump(seo, f, indent=4)
    print(f"Generated SEO Metadata package written to: {VOL_PATHS['metadata']}")
    
    youtube = get_authenticated_service()
    if not youtube:
        print("\n=== AUTO-PUBLISH SIMULATION MODE ===")
        print("YouTube API credentials absent. Video has been compiled successfully!")
        print(f"Ready for manual upload or API authorization: {video_path}")
        print(f"PROPOSED SEO TITLE: {seo['title']}")
        print(f"PROPOSED SEO DESCRIPTION: {seo['description'][:200]}...")
        print("=====================================\n")
        return False
        
    # Create the API request body
    body = {
        "snippet": {
            "title": seo["title"],
            "description": seo["description"],
            "tags": seo["tags"],
            "categoryId": "27"  # YouTube Education Category
        },
        "status": {
            "privacyStatus": "draft",  # Upload as draft so YouTube does automated check scans first
            "selfDeclaredMadeForKids": False
        }
    }
    
    # Create media upload object
    media = MediaFileUpload(
        video_path, 
        chunksize=1024*1024, 
        resumable=True, 
        mimetype="video/mp4"
    )
    
    request = youtube.videos().insert(
        part="snippet,status",
        body=body,
        media_body=media
    )
    
    # Upload video with chunk-progress tracking
    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"Uploading Video... {int(status.progress() * 100)}% complete.")
            
    print(f"Upload Successful! Video ID: {response['id']}")
    return True

if __name__ == "__main__":
    publish_video_to_youtube()
