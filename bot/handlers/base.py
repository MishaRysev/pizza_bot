from abc import ABC, abstractmethod
from enum import Enum
from typing import Any

from bot.messenger import Messenger


class HandlerStatus(Enum):
    CONTINUE = "continue"
    STOP = "stop"


def has_callback_fields(callback: dict[str, Any]) -> bool:

    if not callback.get("id"):
        return False

    user = callback.get("from")
    if not (isinstance(user, dict) and user.get("id") is not None):
        return False

    message = callback.get("message")
    if not isinstance(message, dict):
        return False

    chat = message.get("chat")
    if not (isinstance(chat, dict) and chat.get("id") is not None):
        return False

    if message.get("message_id") is None:
        return False

    return True


class Handler(ABC):
    @abstractmethod
    def can_handle(self, update: dict[str, Any], state: str | None) -> bool:
        pass

    @abstractmethod
    def handle(
        self,
        update: dict[str, Any],
        state: str | None,
        messenger: Messenger,
        storage: Any,
    ) -> HandlerStatus:
        pass