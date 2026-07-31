from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from app.keyboards.reply import  menu_keyboard
from app.utils.db import save_users

router = Router()

class Registarion(StatesGroup):
    waiting_for_name = State()
    waiting_for_phone = State()



@router.message(CommandStart())
async def command_start_handler(message: Message, state: FSMContext) -> None:
    await state.set_state(Registarion.waiting_for_name)
    await message.answer(
        "Добро пожаловать в наш онлайн-магазин! \n\n Как вас зовут?",
        reply_markup=ReplyKeyboardMarkup(),
    )

@router.message(Registarion.waiting_for_name)
async def process_name(message: Message, state: FSMContext) -> None:
    await state.update_data(name = message.text)
    await state.set_state(Registarion.waiting_for_phone)
    await message.answer(f"Приятно познакомится, {message.text}! \n\n Введите пожалуйста ваш номер телефона:")

@router.message(Registarion.waiting_for_phone)
async def process_phone(message: Message, state: FSMContext) -> None:
    data = await state.get_data()
    name = data["name"]
    phone = message.text

    save_users(message.from_user.id, name, phone)
    await state.clear()

    await message.answer(
        f"Регистрация прошла успешно:\n\nИмя: {name} \n Телефон: {phone}\n Добро пожаловать!",
        reply_markup=menu_keyboard()
    )
