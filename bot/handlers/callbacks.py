import logging
from typing import Any, Dict
from bot.messenger import Messenger
from config import CATALOG
from storage import sqlite_storage

logger = logging.getLogger(__name__)

def handle_callback(callback_query: Dict[str, Any], messenger: Messenger) -> None:
    callback_id = callback_query["id"]
    user_id = callback_query["from"]["id"]
    chat_id = callback_query["message"]["chat"]["id"]
    message_id = callback_query["message"]["message_id"]
    
    code = callback_query.get("data")

    messenger.answer_callback_query(callback_id)
    
    if not code:
        return

    messenger.delete_message(chat_id, message_id)

    order = sqlite_storage.get_order(user_id)
    if not order or not order["step"]:
        messenger.send_message(chat_id=chat_id, text="Пожалуйста, начните заказ заново: /start")
        return

    step = order["step"]

    if code not in CATALOG[step]:
        messenger.send_message(chat_id=chat_id, text="Что-то пошло не так. Начните заново: /start")
        return

    if step == "pizza":
        sqlite_storage.save_order(user_id, pizza=code, step="size")
        keyboard = {
            "inline_keyboard": [
                [{"text": c, "callback_data": c}] 
                for c in CATALOG["size"].keys()
            ]
        }
        messenger.send_message(chat_id=chat_id, text="Выберите размер:", reply_markup=keyboard)
        
    elif step == "size":
        sqlite_storage.save_order(user_id, size=code, step="drink")
        keyboard = {
            "inline_keyboard": [
                [{"text": c, "callback_data": c}] 
                for c in CATALOG["drink"].keys()
            ]
        }
        messenger.send_message(chat_id=chat_id, text="Выберите напиток:", reply_markup=keyboard)
        
    elif step == "drink":
        sqlite_storage.save_order(user_id, drink=code, step="done")
        final_order = sqlite_storage.get_order(user_id)
        
        summary = f"{final_order['pizza']} {final_order['size']} {final_order['drink']}"
        
        messenger.send_message(chat_id=chat_id, text=summary)
        
        sqlite_storage.clear_order(user_id)