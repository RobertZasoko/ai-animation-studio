import os
import modal
from modal_app import app, image, media_volume
from config import MEDIA_DIR

# We load our modular business segments
import trend_scraper
import script_generator
import media_generator
import video_compositor
import youtube_publisher

@app.function(
    image=image,
    volumes={MEDIA_DIR: media_volume},
    timeout=1800,  # 30 minute maximum timeout for full rendering, compositing, and upload
    schedule=modal.Cron("0 8 * * 1")  # Runs completely autonomously every Monday at 8:00 AM UTC
)
def orchestrate_pipeline():
    """
    Master pipeline orchestrator. Executes all modules sequentially
    inside the cloud-native serverless container.
    """
    print("\n================================================")
    print("STARTING AUTONOMOUS AI-ANIMATION PIPELINE TICK")
    print("================================================\n")
    
    # 1. Run Content Research System to pick the best topic
    print("[PIPELINE STEP 1/5] Initiating trend discovery...")
    winner = trend_scraper.run_opportunity_scorer()
    
    # 2. Run Story Development System to write script & visual prompts
    print("\n[PIPELINE STEP 2/5] Synthesizing narrative and scripts...")
    script = script_generator.run_script_generator()
    
    # 3. Generate Audio Narrations and AI Video Clips
    print("\n[PIPELINE STEP 3/5] Launching multi-agent AI Asset Generator...")
    media_generator.run_media_generator()
    
    # 4. Composite the individual tracks into a master edited video
    print("\n[PIPELINE STEP 4/5] Executing automated audio/video composite and subtitle rendering...")
    video_path = video_compositor.run_video_compositor()
    
    # 5. Connect to YouTube and publish
    print("\n[PIPELINE STEP 5/5] Pushing final compilation to YouTube Studio...")
    published = youtube_publisher.publish_video_to_youtube()
    
    print("\n================================================")
    print("AUTONOMOUS PIPELINE RUN EXECUTED SUCCESSFULLY!")
    print(f"Master Master Video Output Path: {video_path}")
    print(f"Published to YouTube: {published}")
    print("================================================\n")

@app.local_entrypoint()
def main():
    """
    Allows executing a full test-run of the pipeline locally or on Modal.
    Run 'modal run orchestrator.py' from terminal.
    """
    print("Local invocation detected. Triggering Modal remote pipeline run...")
    orchestrate_pipeline.remote()
