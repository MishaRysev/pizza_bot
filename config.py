import os

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_BASE_URL = os.getenv("TELEGRAM_BASE_URL", "https://api.telegram.org")

CATALOG = {
    "pizza": {
        "margherita": "Маргарита",
        "pepperoni": "Пепперони",
        "four_cheese": "Четыре сыра",
        "hawaiian": "Гавайская",
        "napoletano": "Наполетано",
    },
    "size": {
        "small": "Маленькая",
        "medium": "Средняя",
        "large": "Большая",
    },
    "drink": {
        "juice": "Сок",
        "mors": "Морс",
        "tea": "Чай",
        "cola": "Кола",
        "none": "Без напитка",
    },
}
