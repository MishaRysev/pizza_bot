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
    
    data = callback_query.get("data")

    logger.info(f"Нажата кнопка: {data} (User ID: {user_id})")

    messenger.answer_callback_query(callback_id)
    
    if not data:
        return

    messenger.delete_message(chat_id, message_id)

    order = sqlite_storage.get_order(user_id)
    if not order or not order["step"]:
        logger.warning(f"Заказ не найден для user_id {user_id}")
        messenger.send_message(chat_id=chat_id, text="Пожалуйста, начните заказ заново: /start")
        return

    try:
        step, code = data.split(":", 1)
    except ValueError:
        messenger.send_message(chat_id=chat_id, text="Некорректные данные. Начните заново: /start")
        return

    logger.info(f"Текущий шаг в БД: {order['step']}, шаг из кнопки: {step}")

    if step != order["step"] or code not in CATALOG[step]:
        logger.warning("Шаг или код не совпадают с БД!")
        messenger.send_message(chat_id=chat_id, text="Что-то пошло не так. Начните заново: /start")
        return

    if step == "pizza":
        sqlite_storage.save_order(user_id, pizza=code, step="size")
        keyboard = {"inline_keyboard": [[{"text": name, "callback_data": f"size:{c}"}] for c, name in CATALOG["size"].items()]}
        messenger.send_message(chat_id=chat_id, text="Выберите размер:", reply_markup=keyboard)
    elif step == "size":
        sqlite_storage.save_order(user_id, size=code, step="drink")
        keyboard = {"inline_keyboard": [[{"text": name, "callback_data": f"drink:{c}"}] for c, name in CATALOG["drink"].items()]}
        messenger.send_message(chat_id=chat_id, text="Выберите напиток:", reply_markup=keyboard)
    elif step == "drink":
        sqlite_storage.save_order(user_id, drink=code, step="done")
        final_order = sqlite_storage.get_order(user_id)
        summary = (f"Ваш заказ:\nПицца: {CATALOG['pizza'][final_order['pizza']]}\n"
                   f"Размер: {CATALOG['size'][final_order['size']]}\n"
                   f"Напиток: {CATALOG['drink'][final_order['drink']]}")
        messenger.send_message(chat_id=chat_id, text=summary)
        sqlite_storage.clear_order(user_id)