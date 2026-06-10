import json
import os
import requests
from config import VOL_PATHS, CHANNEL_CONFIG, DASHSCOPE_API_KEY, OPENAI_API_KEY, QWEN_MODEL

def generate_script_from_api(concept: dict) -> dict:
    """
    Calls the Qwen or OpenAI API to draft an elite, multi-agent scripted episode.
    """
    title = concept["title"]
    description = concept["description"]
    
    # Prompt instructing the model to generate the exact JSON schema required by our automated compositing engine
    system_prompt = f"""
You are an expert director, scriptwriter, and cinematic architect for the YouTube channel '{CHANNEL_CONFIG["name"]}'.
The channel theme is: {CHANNEL_CONFIG["theme"]}.
The visual style is: {CHANNEL_CONFIG["style"]}.

Your task is to write a complete 10-scene narrative script based on the selected topic.
You must return your output strictly in JSON format matching the following schema. No extra text or preamble.

Expected JSON schema:
{{
  "title": "The exact title of the video",
  "scenes": [
    {{
      "id": 1,
      "narration": "The exact voiceover text the AI speaker should read for this scene (20-30 seconds of high-fidelity prose).",
      "visual_prompt": "Highly detailed text-to-video prompt for Wan2.1. Specify character, clothes, comic book line art, cinematic lighting, and dark noir color palettes. Ensure visual consistency references.",
      "sound_effect_cue": "e.g., wind blowing, rain falling, typewriter keys",
      "duration_estimate_sec": 6
    }}
  ]
}}
"""

    user_prompt = f"Write the script for the topic: '{title}'. Details: {description}. Make it profound, emotional, and highly engaging."
    
    # Check for DashScope (Qwen) API first, then OpenAI API
    if DASHSCOPE_API_KEY:
        try:
            # Alibaba DashScope Qwen URL
            url = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"
            headers = {
                "Authorization": f"Bearer {DASHSCOPE_API_KEY}",
                "Content-Type": "application/json"
            }
            data = {
                "model": QWEN_MODEL,
                "input": {
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ]
                },
                "parameters": {
                    "result_format": "message"
                }
            }
            res = requests.post(url, headers=headers, json=data, timeout=30)
            res_json = res.json()
            content = res_json["output"]["choices"][0]["message"]["content"]
            # Extract JSON from potential markdown blocks
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0].strip()
            return json.loads(content)
        except Exception as e:
            print(f"Qwen DashScope API call failed: {str(e)}. Attempting OpenAI backup...")
            
    if OPENAI_API_KEY:
        try:
            headers = {
                "Authorization": f"Bearer {OPENAI_API_KEY}",
                "Content-Type": "application/json"
            }
            data = {
                "model": "gpt-4o-mini",
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                "response_format": {"type": "json_object"}
            }
            res = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=data, timeout=30)
            content = res.json()["choices"][0]["message"]["content"]
            return json.loads(content)
        except Exception as e:
            print(f"OpenAI API call failed: {str(e)}.")
            
    raise RuntimeError("No working API credentials found. Invoking robust local procedural backup...")

def generate_procedural_script(concept: dict) -> dict:
    """
    Procedurally constructs a beautiful, cinematic 10-scene philosophical script about Stoicism
    if active API keys are absent or during free trials. This ensures the studio never crashes.
    """
    title = concept["title"]
    print(f"Generating high-fidelity procedural script for topic: {title}...")
    
    # We build a highly polished script layout using classic Stoic themes
    scenes = [
        {
            "id": 1,
            "narration": "We live in an age of constant noise. Every second, a thousand voices demand our attention, our desire, our anxiety. But what if the secret to absolute power was not in reacting, but in choosing complete silence?",
            "visual_prompt": "Cinematic comic book noir style. A solitary man standing in a crowded, blurred modern futuristic metropolis with glowing blue and orange holographic signs. Heavy black outlines, deep shadows, rainy weather, high contrast, dramatic atmosphere, photo-realistic vector style.",
            "sound_effect_cue": "muffled city crowd sounds, rain falling",
            "duration_estimate_sec": 7
        },
        {
            "id": 2,
            "narration": "Two thousand years ago, an emperor named Marcus Aurelius sat in his war tent on the cold Roman frontier. He did not have a smartphone, but he had the weight of the entire known world resting squarely on his shoulders.",
            "visual_prompt": "Cinematic comic book noir style. A Roman emperor with a trimmed beard, wearing red and gold royal battle armor, sitting thoughtfully at a wooden desk inside a candlelit military tent. He is writing on a scroll, glowing amber light, rain beating on canvas backdrop.",
            "sound_effect_cue": "candle crackling, distant thunder",
            "duration_estimate_sec": 8
        },
        {
            "id": 3,
            "narration": "He wrote a private journal, never intended for publication. In it, he wrote a simple, shocking truth: 'You have power over your mind - not external events. Realize this, and you will find strength.'",
            "visual_prompt": "Cinematic comic book noir style. Macro close-up shot of an ancient hand writing Latin characters on aged yellow parchment paper with a quill. Rich ink textures, high contrast shading, glowing golden light.",
            "sound_effect_cue": "quill scratching on paper",
            "duration_estimate_sec": 8
        },
        {
            "id": 4,
            "narration": "This is the core of Stoicism. A philosophy not of cold emotion, but of razor-sharp control. The Stoic divides the world into two columns: what is up to us, and what is not.",
            "visual_prompt": "Cinematic comic book noir style. A visual representation of a mind split in two halves. One half is glowing blue and orderly, filled with neat gears and mathematical equations; the other half is a stormy gray vortex of chaotic shapes.",
            "sound_effect_cue": "mechanical gears spinning softly",
            "duration_estimate_sec": 7
        },
        {
            "id": 5,
            "narration": "Think of an insult hurled at you by a coworker, or a sudden storm that ruins your long-planned vacation. These belong to the outer world. They are completely beyond your grasp. Why wear yourself down trying to control them?",
            "visual_prompt": "Cinematic comic book noir style. A frustrated corporate worker yelling angrily at another calm, stoic man sitting at an office desk. Sharp aggressive red lighting on the angry worker, cool blue serene lighting on the calm worker.",
            "sound_effect_cue": "muffled office chatter, clock ticking",
            "duration_estimate_sec": 8
        },
        {
            "id": 6,
            "narration": "When you allow external events to dictate your mood, you are giving away your freedom. You become a puppet, dancing to the tune of random circumstances and spiteful people.",
            "visual_prompt": "Cinematic comic book noir style. A wooden puppet hanging from strings, its joints controlled by giant glowing golden hands emerging from storm clouds. Dark ominous background, high-contrast spotlight.",
            "sound_effect_cue": "wooden creaking, wind blowing",
            "duration_estimate_sec": 7
        },
        {
            "id": 7,
            "narration": "Instead, the Stoic practices voluntary discomfort. By occasionally eating basic meals, sleeping on the floor, or facing cold weather, you prove to yourself that your fears are illusions.",
            "visual_prompt": "Cinematic comic book noir style. A serene philosopher wearing a simple white tunic, sitting cross-legged on a cold stone floor inside a minimalist ancient temple, staring into a single burning flame.",
            "sound_effect_cue": "crackling campfire",
            "duration_estimate_sec": 7
        },
        {
            "id": 8,
            "narration": "You discover that you can survive on very little. And once you realize you can survive the worst, you become truly unshakeable. Fear of failure dissolves, leaving only raw, focused capability.",
            "visual_prompt": "Cinematic comic book noir style. A powerful silhouette of a man standing atop a high rocky mountain peak during a dramatic lightning storm. He is looking out over a vast ocean, wind whipping through his hair, electric blue lighting.",
            "sound_effect_cue": "loud thunderclap, ocean waves crashing",
            "duration_estimate_sec": 8
        },
        {
            "id": 9,
            "narration": "So tomorrow morning, when chaos inevitably hits, do not react. Take a slow breath. Look the storm in the eye, and whisper: 'You are outside of me. You do not have my permission to control my mind.'",
            "visual_prompt": "Cinematic comic book noir style. Extreme close-up of a man's calm, peaceful eyes. The reflection in his eyes shows a chaotic, fiery storm raging, but his expression remains perfectly tranquil.",
            "sound_effect_cue": "deep heartbeat, wind fading",
            "duration_estimate_sec": 7
        },
        {
            "id": 10,
            "narration": "The world cannot be conquered by changing its path. It is conquered by mastering your own soul. Seek silence. Reclaim your crown. Stay stoic.",
            "visual_prompt": "Cinematic comic book noir style. A close-up of a simple stone crown sitting on a flat marble surface under a warm, dramatic beam of morning sunlight. Dusty gold particles floating in the air, deep shadows.",
            "sound_effect_cue": "glorious soft cinematic pad music swell",
            "duration_estimate_sec": 8
        }
    ]
    
    return {
        "title": title,
        "scenes": scenes
    }

def run_script_generator():
    """
    Main entry point of our Story Development System.
    Loads trends.json, generates the screenplay, and saves it.
    """
    # Load winning trend
    if not os.path.exists(VOL_PATHS["trends"]):
        print("Warning: trends.json not found! Running trend scraper first...")
        from trend_scraper import run_opportunity_scorer
        concept = run_opportunity_scorer()
    else:
        with open(VOL_PATHS["trends"], "r") as f:
            concept = json.load(f)
            
    # Try API first, fallback to procedural
    try:
        script = generate_script_from_api(concept)
    except Exception as e:
        print(f"API script generation bypassed or failed: {str(e)}. Generating elegant procedural backup script...")
        script = generate_procedural_script(concept)
        
    # Save script to shared volume
    os.makedirs(os.path.dirname(VOL_PATHS["script"]), exist_ok=True)
    with open(VOL_PATHS["script"], "w") as f:
        json.dump(script, f, indent=4)
        
    print(f"Script Generation Completed! Total scenes generated: {len(script['scenes'])}")
    print(f"Script saved to: {VOL_PATHS['script']}")
    return script

if __name__ == "__main__":
    run_script_generator()
