from os import getenv
from dotenv import load_dotenv

import asyncio
import logging
from app.utils.logger_config import setup_logger

from aiogram import Bot, Dispatcher

from app.handler.start import router as start_router
from app.handler.products import router as products_router
from app.handler.menu import router as menu_router
from app.handler.command_help import router as help_router
from app.handler.cart import router as cart_router
from app.handler.card import router as card_router

load_dotenv()
TOKEN = getenv("BOT_TOKEN") or ""

setup_logger()
logger = logging.getLogger(name)

dp = Dispatcher()
dp.include_routers(start_router, products_router, menu_router, help_router , cart_router, card_router)

async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)

if name == "main":
    logging.debug("Сообщение типа INFO")
    asyncio.run(main())