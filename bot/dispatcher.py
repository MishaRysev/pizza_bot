import logging
from typing import Any

from bot.handlers import HANDLERS, Handler, HandlerStatus
from bot.messenger import Messenger
from bot.utils import telegram_user_id

logger = logging.getLogger(__name__)


class Dispatcher:
    def __init__(self, messenger: Messenger, storage: Any) -> None:
        self._messenger = messenger
        self._storage = storage
        self._handlers: list[Handler] = list(HANDLERS)

    def add_handlers(self, *handlers: Handler) -> None:
        self._handlers.extend(handlers)

    def _user_state(self, update: dict[str, Any]) -> str | None:
        user_id = telegram_user_id(update)
        if user_id is None:
            return None
        order = self._storage.get_order(user_id)
        if not order:
            return None
        return order.get("step")

    def dispatch(self, update: dict[str, Any]) -> None:
        state = self._user_state(update)
        for handler in self._handlers:
            if not handler.can_handle(update, state):
                continue
            status = handler.handle(update, state, self._messenger, self._storage)
            if status == HandlerStatus.STOP:
                return
        logger.debug("No handler for update %s", update.get("update_id"))