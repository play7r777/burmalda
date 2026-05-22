# Discord to Telegram Voice Join Notifier

Этот проект связывает Discord и Telegram. Когда кто-то заходит в голосовой канал на вашем Discord сервере, бот отправляет вам уведомление в Telegram.

## Требования

- Python 3.10+
- Discord Bot Token
- Telegram Bot Token
- Ваш Telegram Chat ID

## Установка

1. Клонируйте репозиторий.
2. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```
3. Создайте файл `.env` на основе `.env.example` и заполните его вашими токенами:
   ```env
   DISCORD_TOKEN=ваш_токен_дискорд
   TELEGRAM_TOKEN=ваш_токен_телеграм
   TELEGRAM_CHAT_ID=ваш_id_в_телеграм
   ```

## Как получить ID и Токены

1. **Discord Token**: Создайте приложение на [Discord Developer Portal](https://discord.com/developers/applications), создайте бота и скопируйте его токен. Убедитесь, что включены **Privileged Gateway Intents** (Voice State Intent и Member Intent).
2. **Telegram Token**: Создайте бота через [@BotFather](https://t.me/botfather) и получите токен.
3. **Telegram Chat ID**: Узнайте свой ID через [@userinfobot](https://t.me/userinfobot) или аналогичного бота.

## Запуск

```bash
python main.py
```

## Использование

Добавьте Discord бота на свой сервер. Когда кто-то зайдет в любой голосовой канал, вы получите сообщение в Telegram.
