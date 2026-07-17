import os
from dotenv import load_dotenv

# Load environment variables from a .env file if present
load_dotenv()

# ─── Discord Bot Configuration ───────────────────────────────────────────────
# Your Discord bot token (Keep this safe! Use a .env file for cloud hosting)
# It tries to read from the environment variable 'BOT_TOKEN' first.
BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

# Base directory of the project
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Map of User IDs → sound files.
# Each person the bot should react to gets their own audio.
TARGET_USERS = {
    549656236086263838: os.path.join(BASE_DIR, "0627.mp3"),    # existing guy
    818386069178941451: os.path.join(BASE_DIR, "bahaa.mp3"),   # bahaa
}

# Path to your FFmpeg executable.
# On cloud servers (Linux), this is usually just "ffmpeg" as it's installed globally.
# If testing locally on Windows, you can keep your absolute path here or add ffmpeg to your PATH.
if os.name == 'nt':
    FFMPEG_PATH = os.getenv("FFMPEG_PATH", r"E:/websites projects/discord bot/ffmpeg-8.1.2-essentials_build/bin/ffmpeg.exe")
else:
    FFMPEG_PATH = os.getenv("FFMPEG_PATH", "ffmpeg")
