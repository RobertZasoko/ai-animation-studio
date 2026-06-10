# Autonomous AI-Animation Studio

This is a production-ready, cloud-native, API-driven automation studio designed to run on **Modal Labs**. 
It builds and publishes automated weekly videos for our flagship channel **"Neo-Socrates"** (Stoic Philosophy & Mental Models) completely hands-off.

## 🚀 Key Architectural Advantages

1.  **Modal Labs Serverless:** Scales down to $0 when not rendering. All computation (scraping, scripting, rendering, compiling, and publishing) takes place inside highly optimized serverless container clusters.
2.  **Wan2.1 State-Of-The-Art Video:** Integrates directly with the Alibaba DashScope API to leverage high-end, 1920x1080 widescreen video generation.
3.  **100% Free AI Voiceover:** Leverages `edge-tts` to stream human-like, deep, emotional baritone narrations with zero API subscription fees.
4.  **No-Glitch Composite Engine:** Blends visual panning and dynamic animations with automated captions and subtitle shadows, ensuring 100% video-to-audio synchronization.
5.  **Autonomous Cron:** Scheduled to run **every Monday at 8:00 AM UTC** entirely on auto-pilot.

---

## 📂 Project Structure

```text
ai_animation_studio/
├── config.py             # Global API and theme configurations
├── modal_app.py          # Modal cloud app, storage volumes, and image definitions
├── trend_scraper.py      # Content Research: Scrapes RSS feeds and scores concepts
├── script_generator.py   # Story Development: Script generator with procedural backup
├── media_generator.py    # Media Engine: Generates edge-TTS voiceovers and video clips
├── video_compositor.py   # Compositor: Stitches video, adds ambient movement, and captions
├── youtube_publisher.py  # Publisher: Auto-uploads with SEO titles & descriptors
└── orchestrator.py       # Master pipeline coordinator and Modal schedule entrypoint
```

---

## 🛠️ Installation and Setup

### 1. Prerequisite Checks
Ensure you have Python 3.11 and the `uv` toolchain installed:
```bash
python --version
uv --version
```

### 2. Install Modal
Install the Modal CLI wrapper:
```bash
uv pip install modal
```

### 3. Setup Modal Credentials
If you haven't used Modal, run the setup command to link your local CLI to your free-trial cloud dashboard:
```bash
modal setup
```

### 4. Inject Environment Variables
Configure your secret keys on your Modal dashboard (under Settings > Secrets) so the pipeline can access them:
*   `DASHSCOPE_API_KEY` (Required for Wan2.1 API video rendering)
*   `OPENAI_API_KEY` (Optional for LLM scripting; defaults to robust procedural generation)

---

## 🧪 Running and Testing

To execute a complete remote pipeline test run immediately (scraping, scripting, compiling a full sample video inside the cloud volume, and outputting an SEO package):

```bash
modal run orchestrator.py
```

### Download the Compiled Video File
To inspect the master MP4 compilation generated inside your cloud volume, run:
```bash
modal volume get studio-media-volume output_master.mp4 local_test_output.mp4
```

---

## 🤖 Activating Autonomous Scheduling

Once you are satisfied with the test output and ready to let the channel grow on autopilot with zero human intervention:

```bash
modal deploy orchestrator.py
```

This registers the app with Modal’s cloud registry. The pipeline will now wake up, execute, and upload your videos to YouTube **every single Monday at 8:00 AM UTC** entirely on autopilot!
