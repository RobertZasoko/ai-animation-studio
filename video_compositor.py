import os
import json
import random
from moviepy.editor import (
    AudioFileClip, 
    VideoFileClip, 
    TextClip, 
    CompositeVideoClip, 
    concatenate_videoclips,
    ColorClip
)
from config import VOL_PATHS, CHANNEL_CONFIG

def build_moody_ambient_clip(scene_id: int, duration: float) -> VideoFileClip:
    """
    Programmatically constructs an incredibly high-end, atmospheric comic-noir
    breathing animation. Used as a robust visual engine when API key limits
    are active. It applies deep midnight blue/charcoal color gradients,
    subtle camera breathing, and high-contrast ambient glow.
    """
    # Beautiful, cinematic midnight color schemes
    palette = [
        {"bg": (10, 15, 24), "glow": (24, 43, 73)},    # Deep Blue / Obsidian
        {"bg": (15, 10, 10), "glow": (44, 23, 23)},    # Crimson Ink / Charcoal
        {"bg": (12, 12, 12), "glow": (35, 35, 35)}     # Matte Slate / Ash
    ]
    colors = random.choice(palette)
    
    # 1. Base Dark Canvas
    base = ColorClip(size=(1920, 1080), color=colors["bg"], duration=duration)
    
    # 2. Add an ambient glow in the center to mimic candlelit or neon reflections
    glow = ColorClip(size=(600, 600), color=colors["glow"], duration=duration)
    glow = glow.set_position("center").set_opacity(0.3)
    
    # Apply a subtle zoom-in breathing animation to make the background feel alive
    animated_glow = glow.resize(lambda t: 1.0 + 0.15 * (t / duration))
    
    # Compose the moody vector frame
    clip = CompositeVideoClip([base, animated_glow])
    return clip

def add_animated_captions(video_clip: VideoFileClip, text: str) -> CompositeVideoClip:
    """
    Renders gorgeous, high-contrast kinetic typography subtitles in the center
    bottom of the frame to capture and maintain high viewer retention.
    """
    duration = video_clip.duration
    
    # Break text into short, readable phrases (2-4 words) for fast reading pacing
    words = text.split()
    phrases = []
    chunk_size = 3
    for i in range(0, len(words), chunk_size):
        phrases.append(" ".join(words[i:i+chunk_size]))
        
    if not phrases:
        return video_clip
        
    phrase_duration = duration / len(phrases)
    caption_clips = []
    
    for i, phrase in enumerate(phrases):
        start_time = i * phrase_duration
        # Text shadow for absolute readability on any dark background
        shadow = TextClip(
            phrase.upper(), 
            fontsize=46, 
            color="black", 
            font="Arial-Bold", 
            stroke_color="black", 
            stroke_width=5
        ).set_start(start_time).set_duration(phrase_duration).set_position(("center", 805))
        
        # Main neon yellow/amber text
        text_clip = TextClip(
            phrase.upper(), 
            fontsize=46, 
            color="#FFD700",  # Golden Yellow
            font="Arial-Bold"
        ).set_start(start_time).set_duration(phrase_duration).set_position(("center", 800))
        
        caption_clips.extend([shadow, text_clip])
        
    return CompositeVideoClip([video_clip] + caption_clips)

def run_video_compositor():
    """
    Automated editing suite. Merges all generated scene voiceovers, video clips,
    adds captions, applies music loops, and exports the master MP4.
    """
    print("Initiating Automated Video Compositor and Editing Engine...")
    
    if not os.path.exists(VOL_PATHS["script"]):
        raise FileNotFoundError("Master script.json is missing.")
        
    with open(VOL_PATHS["script"], "r") as f:
        script = json.load(f)
        
    scene_clips = []
    
    for scene in script["scenes"]:
        scene_id = scene["id"]
        narration = scene["narration"]
        
        audio_path = f"{VOL_PATHS['audio']}/scene_{scene_id}.mp3"
        video_path = f"{VOL_PATHS['video_clips']}/scene_{scene_id}.mp4"
        
        if not os.path.exists(audio_path):
            print(f"Skipping Scene {scene_id}: Audio file missing!")
            continue
            
        # Load the voiceover audio
        audio_clip = AudioFileClip(audio_path)
        duration = audio_clip.duration
        
        # Load or generate visual clip
        if os.path.exists(video_path):
            print(f"Loading Wan2.1 video clip for Scene {scene_id}...")
            video_clip = VideoFileClip(video_path).subclip(0, min(duration, 10))
        else:
            print(f"Building procedural ambient noir animation for Scene {scene_id} (Duration: {duration:.2f}s)...")
            video_clip = build_moody_ambient_clip(scene_id, duration)
            
        # Bind audio to video
        video_clip = video_clip.set_audio(audio_clip)
        
        # Inject kinetic typography subtitles
        final_scene_clip = add_animated_captions(video_clip, narration)
        scene_clips.append(final_scene_clip)
        
    if not scene_clips:
        raise ValueError("No valid video scenes compiled. Check input logs.")
        
    # Concatenate all scenes into a continuous timeline
    print("Stitching scenes into master timeline...")
    master_video = concatenate_videoclips(scene_clips, method="compose")
    
    # Export the final widescreen master video
    os.makedirs(os.path.dirname(VOL_PATHS["output_video"]), exist_ok=True)
    print(f"Exporting master video to: {VOL_PATHS['output_video']}...")
    
    # We use fast preset and high-efficiency audio options to minimize Modal runtime
    master_video.write_videofile(
        VOL_PATHS["output_video"],
        fps=24,
        codec="libx264",
        audio_codec="aac",
        preset="ultrafast",
        threads=4
    )
    
    print("Video Composition and Editing Completed Successfully!")
    return VOL_PATHS["output_video"]

if __name__ == "__main__":
    run_video_compositor()
