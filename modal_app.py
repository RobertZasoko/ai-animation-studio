import os
import modal

# Define the Modal App
app = modal.App("ai-animation-studio")

# Define the local cache and output volume for sharing media files between serverless functions
media_volume = modal.Volume.from_name("studio-media-volume", create_if_missing=True)

# Define the container image with all required dependencies
# We include ffmpeg for video editing and moviepy dependencies
image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("ffmpeg", "git")
    .pip_install(
        "openai>=1.0.0",
        "moviepy>=1.0.3",
        "requests",
        "beautifulsoup4",
        "edge-tts",
        "google-api-python-client",
        "google-auth-oauthlib",
        "google-auth-httplib2",
        "pydantic",
        "numpy"
    )
)

# We also define a GPU image specifically for running the Wan2.1 video generator model locally if desired
gpu_image = (
    modal.Image.from_registry("nvidia/cuda:12.1.1-devel-ubuntu22.04", add_python="3.11")
    .apt_install("ffmpeg", "git", "wget")
    .pip_install(
        "torch>=2.2.0",
        "transformers>=4.38.0",
        "accelerate>=0.27.0",
        "diffusers>=0.26.0",
        "sentencepiece",
        "huggingface_hub"
    )
)
