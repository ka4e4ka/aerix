from aiogram import Router, types
from aiogram.filters import CommandStart
from keyboards.main_menu import main_menu_kb
from utils.users import add_user

router = Router()

@router.message(CommandStart())
async def cmd_start(message: types.Message):
    await add_user(message.from_user.id, message.from_user.username)
    await message.answer(
        "Привіт!\n\nВітаємо на курсі по AI 🚀\n\nТут ти зможеш отримати доступ до 10 лекцій по штучному інтелекту.",
        reply_markup=main_menu_kb()
    )
