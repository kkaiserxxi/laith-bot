# 🎵 Discord Voice-Greeting Bot

A bot that automatically joins a voice channel when a specific user connects, plays an audio file, and disconnects once playback finishes.

## Features

- **Auto-join** – Detects when a target user joins any voice channel and follows them in.
- **Auto-play** – Plays a local audio file (MP3, WAV, OGG, etc.) via FFmpeg.
- **Auto-disconnect** – Uses the `after` callback in `voice_client.play()` to disconnect the instant playback ends.
- **Early-leave handling** – If the target user leaves mid-playback, the bot stops and disconnects cleanly.
- **Crash-resistant** – Wrapped in try/except blocks so a missing file, timeout, or unexpected state won't crash the bot.

---

## Prerequisites

| Dependency | Why |
|---|---|
| **Python 3.10+** | Type-union syntax (`X \| None`) is used |
| **FFmpeg** | Required by discord.py to encode/decode audio |
| **discord.py[voice]** | The Discord API wrapper with voice support |
| **PyNaCl** | Required for voice encryption |

### Installing FFmpeg

- **Windows** – Download from [ffmpeg.org](https://ffmpeg.org/download.html), extract, and add `bin/` to your PATH (or set `FFMPEG_PATH` in `config.py`).
- **Linux** – `sudo apt install ffmpeg`
- **macOS** – `brew install ffmpeg`

---

## Setup

1. **Clone / copy** this folder.

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Edit `config.py`:**
   ```python
   BOT_TOKEN       = "your-bot-token-here"
   TARGET_USER_ID  = 123456789012345678   # The user to watch
   SOUND_FILE      = "sound.mp3"          # Path to your audio file
   FFMPEG_PATH     = "ffmpeg"             # Or full path to ffmpeg.exe
   ```

4. **Place your audio file** (e.g. `sound.mp3`) in the same folder, or update `SOUND_FILE` with the full path.

5. **Run the bot:**
   ```bash
   python bot.py
   ```

---

## Discord Developer Portal Setup

1. Go to [discord.com/developers/applications](https://discord.com/developers/applications).
2. Create a **New Application** → go to the **Bot** tab → copy the **Token**.
3. Under **Privileged Gateway Intents**, make sure **Server Members Intent** is enabled (optional but recommended).
4. Go to **OAuth2 → URL Generator**:
   - Scopes: `bot`
   - Bot Permissions: `Connect`, `Speak`
5. Use the generated URL to invite the bot to your server.

---

## How It Works

```
User joins voice channel
        │
        ▼
on_voice_state_update fires
        │
        ▼
Bot connects to the same channel
        │
        ▼
FFmpegPCMAudio loads sound.mp3
        │
        ▼
voice_client.play(source, after=disconnect_callback)
        │
        ▼
Sound finishes → after callback fires
        │
        ▼
Bot disconnects automatically
```

---

## File Structure

```
discord bot/
├── bot.py              # Main bot logic
├── config.py           # Token, user ID, file paths
├── requirements.txt    # Python dependencies
├── sound.mp3           # Your audio file (you provide this)
└── README.md           # This file
```
