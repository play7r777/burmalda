from aiogram import Bot
from config import TELEGRAM_TOKEN, TELEGRAM_CHAT_ID

# Initialize bot only once if token exists
_bot = None
if TELEGRAM_TOKEN:
    _bot = Bot(token=TELEGRAM_TOKEN)

async def send_telegram_notification(message: str):
    if not _bot or not TELEGRAM_CHAT_ID:
        print("Telegram configuration missing. Cannot send notification.")
        return

    try:
        await _bot.send_message(chat_id=TELEGRAM_CHAT_ID, text=message)
    except Exception as e:
        print(f"Failed to send Telegram message: {e}")

async def close_telegram_session():
    if _bot:
        await _bot.session.close()
