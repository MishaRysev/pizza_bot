from typing import Any


def telegram_user_id(update: dict[str, Any]) -> int | None:
    if isinstance(update.get("message"), dict):
        user = update["message"].get("from")
        if isinstance(user, dict):
            return user.get("id")

    if isinstance(update.get("callback_query"), dict):
        user = update["callback_query"].get("from")
        if isinstance(user, dict):
            return user.get("id")

    return None