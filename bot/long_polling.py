import logging
from bot.dispatcher import Dispatcher
from bot.messenger import Messenger

logger = logging.getLogger(__name__)

def run_long_polling(dispatcher: Dispatcher, messenger: Messenger) -> None:
    offset = 0
    logger.info("Бот запущен и ожидает обновлений...")
    while True:
        updates = messenger.get_updates(offset=offset, timeout=30, limit=100, allowed_updates=["message", "callback_query"])
        for update in updates:
            offset = update["update_id"] + 1
            try:
                dispatcher.dispatch(update)
            except Exception:
                logger.exception("Ошибка при обработке обновления %s", update["update_id"])
