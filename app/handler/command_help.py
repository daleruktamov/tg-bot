from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message

router = Router()

HELP_TEXT = """
Справка по боту

Команды:
/start - запустить бота
/menu - открыть главное меню
/help - помощь по использованию бота


Кнопки меню:
🛍️ Товары - Просмотр каталога товаров
💳 Дискотная карта - Ваша персональная скидочная карта
❓Помощь - Помошь

Если возникли проблемы свяжитесь с нашим администратором @Djamolov_Sardor
"""


@router.message(F.text == "❓Помощь")
async def button_help_handler(message: Message):
    await message.answer(HELP_TEXT)

@router.message(Command('help'))
async def button_help_handler(message: Message):
    await message.answer(HELP_TEXT)
