from aiogram import Router, types
from keyboards.main_menu import main_menu_kb

router = Router()

@router.message(lambda msg: msg.text == "🔙 Головне меню")
async def to_main_menu(message: types.Message):
    await message.answer("Головне меню:", reply_markup=main_menu_kb())
