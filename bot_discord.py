import discord
from discord.ext import commands
from config import DISCORD_TOKEN
from bot_telegram import send_telegram_notification

intents = discord.Intents.default()
intents.voice_states = True
intents.members = True # Useful to get member names accurately

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Discord bot logged in as {bot.user}")

@bot.event
async def on_voice_state_update(member, before, after):
    # Check if the user joined a voice channel
    # 'before.channel' is None if they weren't in a channel, 'after.channel' is not None if they are now in one
    if before.channel is None and after.channel is not None:
        message = f"🔔 {member.display_name} зашел в голосовой канал: {after.channel.name} на сервере {after.channel.guild.name}"
        print(message)
        await send_telegram_notification(message)

async def start_discord_bot():
    if not DISCORD_TOKEN:
        print("Discord token missing. Cannot start Discord bot.")
        return
    await bot.start(DISCORD_TOKEN)
