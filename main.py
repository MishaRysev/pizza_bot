import logging

from bot.dispatcher import Dispatcher
from bot.long_polling import run_long_polling
from bot.telegram_messenger import TelegramMessenger
from storage import sqlite_storage

logging.basicConfig(level=logging.INFO)


def main() -> None:
    sqlite_storage.init_db()
    messenger = TelegramMessenger()
    dispatcher = Dispatcher(messenger, sqlite_storage)
    run_long_polling(dispatcher, messenger)


if __name__ == "__main__":
    main()