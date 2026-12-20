from typing import Any

from bot.handlers.base import Handler, HandlerStatus
from bot.messenger import Messenger
from config import CATALOG


class StartHandler(Handler):
    def can_handle(self, update: dict[str, Any], state: str | None) -> bool:
        message = update.get("message")
        if not isinstance(message, dict):
            return False
        if message.get("text") != "/start":
            return False

        chat = message.get("chat")
        if not (isinstance(chat, dict) and chat.get("id") is not None):
            return False

        user = message.get("from")
        if not (isinstance(user, dict) and user.get("id") is not None):
            return False

        return True

    def handle(
        self,
        update: dict[str, Any],
        state: str | None,
        messenger: Messenger,
        storage: Any,
    ) -> HandlerStatus:
        message = update["message"]
        chat_id = message["chat"]["id"]
        user_id = message["from"]["id"]

        storage.clear_order(user_id)

        keyboard = {
            "inline_keyboard": [
                [{"text": CATALOG["pizza"][code], "callback_data": code}]
                for code in CATALOG["pizza"]
            ]
        }
        messenger.send_message(chat_id=chat_id, text="Выберите пиццу:", reply_markup=keyboard)
        storage.save_order(user_id, step="pizza")
        return HandlerStatus.STOP