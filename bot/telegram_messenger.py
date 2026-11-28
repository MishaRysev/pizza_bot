import json
import logging
from typing import Any, Dict, List, Optional
import requests
from bot.messenger import Messenger
from config import TELEGRAM_BASE_URL, TELEGRAM_TOKEN

logger = logging.getLogger(__name__)

class TelegramMessenger(Messenger):
    def _call_api(self, method: str, payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        url = f"{TELEGRAM_BASE_URL}/bot{TELEGRAM_TOKEN}/{method}"
        try:
            response = requests.post(url, data=payload, timeout=60)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as exc:
            logger.error("Ошибка при вызове метода %s: %s", method, exc)
            if hasattr(exc, 'response') and exc.response is not None:
                logger.error("Ответ сервера Telegram: %s", exc.response.text)
            return {"ok": False}

    def send_message(self, chat_id: int, text: str, reply_markup: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        payload: Dict[str, Any] = {"chat_id": chat_id, "text": text}
        if reply_markup is not None:
            payload["reply_markup"] = json.dumps(reply_markup)
        return self._call_api("sendMessage", payload)

    def delete_message(self, chat_id: int, message_id: int) -> Dict[str, Any]:
        return self._call_api("deleteMessage", {"chat_id": chat_id, "message_id": message_id})

    def answer_callback_query(self, callback_query_id: str) -> Dict[str, Any]:
        return self._call_api("answerCallbackQuery", {"callback_query_id": callback_query_id})

    def get_updates(self, offset: int, timeout: int = 30, limit: int = 100, allowed_updates: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        payload: Dict[str, Any] = {"offset": offset, "timeout": timeout, "limit": limit}
        if allowed_updates is not None:
            payload["allowed_updates"] = json.dumps(allowed_updates)
        response = self._call_api("getUpdates", payload)
        return response.get("result", []) if response.get("ok") else []