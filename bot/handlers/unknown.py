from typing import Any

from bot.handlers.base import Handler, HandlerStatus
from bot.messenger import Messenger


class UnknownHandler(Handler):
    def can_handle(self, update: dict[str, Any], state: str | None) -> bool:
        callback = update.get("callback_query")
        if isinstance(callback, dict):
            return bool(callback.get("id"))

        message = update.get("message")
        if not isinstance(message, dict):
            return False
        if message.get("text") == "/start":
            return False

        chat = message.get("chat")
        return isinstance(chat, dict) and chat.get("id") is not None

    def handle(
        self,
        update: dict[str, Any],
        state: str | None,
        messenger: Messenger,
        storage: Any,
    ) -> HandlerStatus:
        callback = update.get("callback_query")
        if isinstance(callback, dict):
            messenger.answer_callback_query(callback["id"])
            message = callback.get("message")
            if isinstance(message, dict):
                chat = message.get("chat")
                if isinstance(chat, dict) and chat.get("id") is not None:
                    chat_id = chat["id"]
                    message_id = message.get("message_id")
                    if message_id is not None:
                        messenger.delete_message(chat_id, message_id)
                    messenger.send_message(
                        chat_id=chat_id,
                        text="Пожалуйста, начните заказ заново: /start",
                    )
            return HandlerStatus.STOP

        message = update["message"]
        chat_id = message["chat"]["id"]
        messenger.send_message(
            chat_id=chat_id,
            text="Я вас не понимаю. Пожалуйста, начните заказ с команды /start.",
        )
        return HandlerStatus.STOP