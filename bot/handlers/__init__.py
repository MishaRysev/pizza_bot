from bot.handlers.base import Handler, HandlerStatus
from bot.handlers.drink import DrinkHandler
from bot.handlers.pizza import PizzaHandler
from bot.handlers.size import SizeHandler
from bot.handlers.start import StartHandler
from bot.handlers.unknown import UnknownHandler

HANDLERS: list[Handler] = [
    StartHandler(),
    PizzaHandler(),
    SizeHandler(),
    DrinkHandler(),
    UnknownHandler(),
]

__all__ = [
    "Handler",
    "HandlerStatus",
    "StartHandler",
    "PizzaHandler",
    "SizeHandler",
    "DrinkHandler",
    "UnknownHandler",
    "HANDLERS",
]