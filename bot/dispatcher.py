from typing import Any, Dict
from bot.handlers import callbacks, start, unknown
from bot.messenger import Messenger

class Dispatcher:
    def __init__(self, messenger: Messenger) -> None:
        self.messenger = messenger

    def dispatch(self, update: Dict[str, Any]) -> None:
        if "message" in update:
            self._handle_message(update["message"])
        elif "callback_query" in update:
            self._handle_callback(update["callback_query"])

    def _handle_message(self, message: Dict[str, Any]) -> None:
        if message.get("text") == "/start":
            start.handle_start(message, self.messenger)
        else:
            unknown.handle_unknown(message, self.messenger)

    def _handle_callback(self, callback_query: Dict[str, Any]) -> None:
        callbacks.handle_callback(callback_query, self.messenger)
