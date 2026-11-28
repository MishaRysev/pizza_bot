from typing import Any, Dict
from bot.messenger import Messenger
from config import CATALOG
from storage import sqlite_storage

def handle_start(message: Dict[str, Any], messenger: Messenger) -> None:
    chat_id = message["chat"]["id"]
    user_id = message["from"]["id"]
    sqlite_storage.clear_order(user_id)
    keyboard = {"inline_keyboard": [[{"text": name, "callback_data": f"pizza:{code}"}] for code, name in CATALOG["pizza"].items()]}
    messenger.send_message(chat_id=chat_id, text="Выберите пиццу:", reply_markup=keyboard)
    sqlite_storage.save_order(user_id, step="pizza")
