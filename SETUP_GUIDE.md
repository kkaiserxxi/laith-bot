# 🛠️ Setup Guide — Discord Voice-Greeting Bot

Follow these steps **in order** to get the bot up and running.

---

## Step 1: Install Python 3.10+

- Download from [python.org](https://www.python.org/downloads/)
- During installation, **check "Add Python to PATH"**
- Verify: open a terminal and run:
  ```
  python --version
  ```

---

## Step 2: Install Python Dependencies

Open a terminal in this folder and run:

```
pip install -r requirements.txt
```

This installs:
- `discord.py[voice]` — Discord API wrapper with voice support
- `PyNaCl` — Required for voice encryption

---

## Step 3: Install FFmpeg

FFmpeg is required to play audio in voice channels.

1. Download from [ffmpeg.org/download.html](https://ffmpeg.org/download.html)
   - Or direct Windows builds: [gyan.dev/ffmpeg/builds](https://www.gyan.dev/ffmpeg/builds/)
   - Download the **"essentials"** build
2. Extract the zip to a folder, e.g. `C:\ffmpeg`
3. **Option A** — Add to system PATH:
   - Search "Environment Variables" in Windows
   - Edit the `Path` variable → Add `C:\ffmpeg\bin`
4. **Option B** — Set the path directly in `config.py`:
   ```python
   FFMPEG_PATH = r"C:\ffmpeg\bin\ffmpeg.exe"
   ```

---

## Step 4: Create a Discord Bot

1. Go to [discord.com/developers/applications](https://discord.com/developers/applications)
2. Click **"New Application"** → give it a name → click **Create**
3. Go to the **"Bot"** tab on the left
4. Click **"Reset Token"** → **Copy the token** (save it, you can only see it once!)
5. Scroll down to **"Privileged Gateway Intents"**:
   - ✅ Enable **Server Members Intent** (recommended)
6. Go to **"OAuth2" → "URL Generator"** on the left:
   - Under **Scopes**, check: ✅ `bot`
   - Under **Bot Permissions**, check: ✅ `Connect` and ✅ `Speak`
7. Copy the generated URL at the bottom → open it in your browser
8. Select your server → **Authorize** the bot

---

## Step 5: Edit `config.py`

Open `config.py` and fill in your values:

```python
# Paste your bot token (from Step 4)
BOT_TOKEN = "paste-your-token-here"

# Your target user's Discord ID (see below how to get it)
TARGET_USER_ID = 123456789012345678

# Audio file — already set to 123.mp3 which is in this folder
SOUND_FILE = "123.mp3"

# FFmpeg path — leave as "ffmpeg" if you added it to PATH,
# otherwise set the full path (see Step 3)
FFMPEG_PATH = "ffmpeg"
```

### How to get a User ID:
1. Open Discord → go to **Settings → Advanced**
2. Enable **Developer Mode**
3. Right-click the user you want the bot to react to
4. Click **"Copy User ID"**
5. Paste it as `TARGET_USER_ID` in `config.py`

---

## Step 6: Run the Bot

```
python bot.py
```

You should see:
```
Bot is online as YourBotName#1234 (ID: ...)
Watching for User ID: ...
```

Now when the target user joins a voice channel, the bot will:
1. Join the same channel
2. Play `123.mp3`
3. Disconnect automatically when done

---

## ❓ Troubleshooting

| Problem | Fix |
|---|---|
| `"Please set your bot token"` | You forgot to paste your token in `config.py` |
| `"Sound file not found"` | Make sure `123.mp3` is in this folder |
| `"ffmpeg was not found"` | FFmpeg isn't installed or not on PATH — set `FFMPEG_PATH` in `config.py` |
| Bot is online but doesn't join | Check that `TARGET_USER_ID` is correct and the bot has `Connect` + `Speak` permissions |
| No sound plays | Make sure the audio file isn't corrupted — try playing it normally first |
| `"Opus library not loaded"` | Run `pip install PyNaCl` again |

---

## 📁 File Structure

```
discord bot/
├── bot.py              ← Main bot logic
├── config.py           ← Your settings (token, user ID, etc.)
├── requirements.txt    ← Python dependencies
├── 123.mp3             ← Audio file the bot plays
├── SETUP_GUIDE.md      ← This file
└── README.md           ← Project overview
```
