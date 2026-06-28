import os
from dotenv import load_dotenv

# Load environment variables from a .env file if present
load_dotenv()

# ─── Discord Bot Configuration ───────────────────────────────────────────────
# Your Discord bot token (Keep this safe! Use a .env file for cloud hosting)
# It tries to read from the environment variable 'BOT_TOKEN' first.
BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

# The User ID of the person the bot should react to.
TARGET_USER_ID = 410072635670528001  # Replace with the actual user ID

# Base directory of the project
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Path to the audio file the bot will play.
# Using a relative path so it works on any computer or cloud server.
SOUND_FILE = os.path.join(BASE_DIR, "0627.mp3")

# Path to your FFmpeg executable.
# On cloud servers (Linux), this is usually just "ffmpeg" as it's installed globally.
# If testing locally on Windows, you can keep your absolute path here or add ffmpeg to your PATH.
if os.name == 'nt':
    FFMPEG_PATH = os.getenv("FFMPEG_PATH", r"E:/websites projects/discord bot/ffmpeg-8.1.2-essentials_build/bin/ffmpeg.exe")
else:
    FFMPEG_PATH = os.getenv("FFMPEG_PATH", "ffmpeg")
