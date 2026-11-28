from typing import Any, Dict
from bot.messenger import Messenger

def handle_unknown(message: Dict[str, Any], messenger: Messenger) -> None:
    chat_id = message["chat"]["id"]
    messenger.send_message(chat_id=chat_id, text="Я вас не понимаю. Пожалуйста, начните заказ с команды /start.")
