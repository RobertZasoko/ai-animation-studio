import os

# Volume Mount Point inside the Modal container
MEDIA_DIR = "/media"

# File paths within the shared Modal Volume
VOL_PATHS = {
    "trends": f"{MEDIA_DIR}/trends.json",
    "script": f"{MEDIA_DIR}/script.json",
    "audio": f"{MEDIA_DIR}/audio",
    "video_clips": f"{MEDIA_DIR}/video_clips",
    "output_video": f"{MEDIA_DIR}/output_master.mp4",
    "metadata": f"{MEDIA_DIR}/metadata.json",
    "auth_tokens": f"{MEDIA_DIR}/oauth_tokens.json",
}

# API Configuration and Endpoints
# Using DashScope / Alibaba Cloud for the Qwen / Wan API
DASHSCOPE_API_KEY = os.environ.get("DASHSCOPE_API_KEY", "")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "")

# DashScope / Qwen API details
QWEN_MODEL = "qwen-max"  # Elite Qwen LLM for advanced creative writing
WAN_VIDEO_MODEL = "wan-2.1-t2v-14b"  # State-of-the-art text-to-video model

# Channel Configuration for the Flagship: "Neo-Socrates"
CHANNEL_CONFIG = {
    "name": "Neo-Socrates",
    "theme": "Animated Stoicism & Mental Models for Modern Minds",
    "style": "High-contrast Comic Book Noir with deep dramatic shadows",
    "target_length_sec": 600,  # 10 minutes (Ideal for mid-roll ads and YouTube algorithm)
    "voice_rate": "+0%",       # Pitch and speed modifiers
    "voice_name": "en-US-ChristopherNeural",  # High-quality neural male deep baritone
}
