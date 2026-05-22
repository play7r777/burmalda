import asyncio
from bot_discord import start_discord_bot
from bot_telegram import close_telegram_session

async def main():
    try:
        await start_discord_bot()
    finally:
        await close_telegram_session()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot stopped.")
