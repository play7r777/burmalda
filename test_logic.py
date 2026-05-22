import asyncio
import unittest
from unittest.mock import MagicMock, AsyncMock, patch

# Mocking config AND Bot before importing bot_discord/bot_telegram
with patch('config.DISCORD_TOKEN', 'fake_discord_token'), \
     patch('config.TELEGRAM_TOKEN', '123456789:ABCDEFGHabcdefghABCDEFGHabcdefghABC'), \
     patch('config.TELEGRAM_CHAT_ID', 'fake_chat_id'), \
     patch('aiogram.Bot', return_value=MagicMock()):

    from bot_discord import on_voice_state_update

class TestBotLogic(unittest.IsolatedAsyncioTestCase):

    @patch('bot_discord.send_telegram_notification', new_callable=AsyncMock)
    async def test_on_voice_state_update_joins(self, mock_send_notification):
        # Setup mocks
        member = MagicMock()
        member.display_name = "TestUser"

        before = MagicMock()
        before.channel = None

        after = MagicMock()
        after.channel.name = "TestChannel"
        after.channel.guild.name = "TestGuild"

        # Call the event handler
        await on_voice_state_update(member, before, after)

        # Verify that send_telegram_notification was called
        mock_send_notification.assert_called_once()
        args, _ = mock_send_notification.call_args
        self.assertIn("TestUser", args[0])
        self.assertIn("TestChannel", args[0])
        self.assertIn("TestGuild", args[0])

    @patch('bot_discord.send_telegram_notification', new_callable=AsyncMock)
    async def test_on_voice_state_update_switches(self, mock_send_notification):
        member = MagicMock()
        before = MagicMock()
        before.channel = MagicMock() # Already in a channel

        after = MagicMock()
        after.channel = MagicMock()

        await on_voice_state_update(member, before, after)

        mock_send_notification.assert_not_called()

if __name__ == '__main__':
    unittest.main()
