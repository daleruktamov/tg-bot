from aiogram.types import ReplyKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder

def menu_builder(params: list[str] | None) -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()
    if params:
        for opt in params:
            builder.button(text=opt)
    builder.adjust(1)
    return builder.as_markup(resize_keyboard=True)

def menu_keyboard() -> ReplyKeyboardMarkup:
    return menu_builder(["Товары", "Дискотная карта", "? Помошь", " Корзина"])

def categories_builder() -> ReplyKeyboardMarkup:
    return menu_builder(["Телефоны", "i Мебель", "Одежда"])

def products_builder(product_names: list[str]) -> ReplyKeyboardMarkup:
    return menu_builder(product_names + ["K категориям"])