"""
Discord Voice-Greeting Bot
───────────────────────────
Watches for a specific user to join a voice channel, then:
  1. Joins the same channel.
  2. Plays a local audio file via FFmpeg.
  3. Automatically disconnects the moment playback finishes
     (using the `after` callback inside voice_client.play()).
"""

import os
import asyncio
import logging

import discord
from discord.ext import commands
from aiohttp import web

from config import BOT_TOKEN, TARGET_USERS, FFMPEG_PATH

# ─── Logging ─────────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s  %(message)s",
)
log = logging.getLogger("voice-bot")

# ─── Bot setup ───────────────────────────────────────────────────────────────
intents = discord.Intents.default()
intents.voice_states = True          # Required to receive voice-state updates
intents.message_content = False      # Not needed for this bot

bot = commands.Bot(command_prefix="!", intents=intents)


# ─── Helpers ─────────────────────────────────────────────────────────────────

async def disconnect_voice_client(voice_client: discord.VoiceClient) -> None:
    """Safely disconnect the voice client if it is still connected."""
    try:
        if voice_client.is_connected():
            await voice_client.disconnect()
            log.info("Disconnected from voice channel.")
    except Exception as exc:
        log.warning("Error while disconnecting: %s", exc)


def make_after_callback(voice_client: discord.VoiceClient, loop: asyncio.AbstractEventLoop):
    """
    Return a callback suitable for voice_client.play(source, after=...).

    The callback schedules a coroutine on the bot's event loop so that
    disconnect happens cleanly (asyncio functions cannot be called directly
    from the audio thread).
    """
    def _after(error):
        if error:
            log.error("Playback error: %s", error)
        else:
            log.info("Playback finished successfully.")
        # Schedule the async disconnect on the event loop
        asyncio.run_coroutine_threadsafe(disconnect_voice_client(voice_client), loop)

    return _after


# ─── Events ──────────────────────────────────────────────────────────────────

async def handle_ping(request):
    return web.Response(text="Bot is running!")

async def web_server():
    app = web.Application()
    app.add_routes([web.get('/', handle_ping)])
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 8080))
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()
    log.info("Dummy web server started on port %s", port)

@bot.event
async def on_ready():
    log.info("Bot is online as %s (ID: %s)", bot.user, bot.user.id)
    for uid, sfile in TARGET_USERS.items():
        log.info("Watching for User ID: %s → %s", uid, os.path.abspath(sfile))
    
    # Start the dummy web server for Render health checks
    bot.loop.create_task(web_server())


@bot.event
async def on_voice_state_update(
    member: discord.Member,
    before: discord.VoiceState,
    after: discord.VoiceState,
):
    """
    Combined handler:
      • If the target user JOINS → play sound.
      • If the target user LEAVES while the bot is playing → stop & disconnect.
    """
    # Only react to users in our target list
    if member.id not in TARGET_USERS:
        return

    sound_file = TARGET_USERS[member.id]

    # ── TARGET USER JOINS ────────────────────────────────────────────────
    if after.channel is not None:
        # Ignore same-channel updates (mute / deafen)
        if before.channel == after.channel:
            return
        await _handle_target_user_joined(member, after.channel, sound_file)
        return

    # ── TARGET USER LEAVES while bot is playing ──────────────────────────
    if after.channel is None:
        voice_client: discord.VoiceClient | None = member.guild.voice_client
        if voice_client and voice_client.is_connected():
            log.info("Target user %s left voice — stopping playback and disconnecting.", member)
            if voice_client.is_playing():
                voice_client.stop()
            await disconnect_voice_client(voice_client)
        return


async def _handle_target_user_joined(member: discord.Member, target_channel: discord.abc.Connectable, sound_file: str):
    """Core logic: connect → play → auto-disconnect via after callback."""

    log.info(
        "Target user %s joined '%s' in guild '%s'.",
        member, target_channel.name, member.guild.name,
    )

    # Check the audio file exists
    if not os.path.isfile(sound_file):
        log.error("Sound file not found: %s", os.path.abspath(sound_file))
        return

    # If bot is already connected in this guild, clean up first
    voice_client: discord.VoiceClient | None = member.guild.voice_client
    if voice_client is not None:
        if voice_client.is_playing():
            voice_client.stop()
        if voice_client.is_connected():
            await voice_client.disconnect()
            log.info("Disconnected existing voice session before reconnecting.")

    # Connect
    try:
        voice_client = await target_channel.connect(timeout=30.0, self_deaf=True)
        log.info("Connected to '%s'.", target_channel.name)
    except asyncio.TimeoutError:
        log.error("Timed out trying to connect to '%s'.", target_channel.name)
        return
    except discord.ClientException as exc:
        log.error("Could not connect: %s", exc)
        return

    # Play audio with the `after` callback for auto-disconnect
    try:
        source = discord.FFmpegPCMAudio(
            source=sound_file,
            executable=FFMPEG_PATH,
        )
        source = discord.PCMVolumeTransformer(source, volume=1.0)

        after_cb = make_after_callback(voice_client, bot.loop)
        voice_client.play(source, after=after_cb)
        log.info("Now playing '%s' for %s…", sound_file, member)

    except Exception as exc:
        log.error("Failed to play audio: %s", exc)
        await disconnect_voice_client(voice_client)


# ─── Entry point ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        raise SystemExit(
            "⚠  Please set your bot token in config.py before running!"
        )
    bot.run(BOT_TOKEN)
