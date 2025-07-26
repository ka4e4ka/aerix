from aiogram import Router, types
from aiogram.filters import CommandStart
from keyboards.main_menu import main_menu_kb
from aiogram.utils.keyboard import InlineKeyboardBuilder

router = Router()

@router.message(CommandStart())
async def cmd_start(message: types.Message):
    text = (
        "<b>🤖 Вітаємо у Telegram-курсі з Штучного Інтелекту!</b>\n\n"
        "ШІ (Artificial Intelligence) — це не лише майбутнє, а вже сьогодення. "
        "На цьому курсі ти:\n"
        "• Дізнаєшся, як працюють нейронні мережі та алгоритми машинного навчання\n"
        "• Спробуєш створити прості AI-проєкти\n"
        "• Отримаєш практичні PDF-матеріали\n\n"
        "🚀 <b>Почнемо з першої лекції!</b>"
    )
    builder = InlineKeyboardBuilder()
    builder.button(text="Відкрити Лекцію 1", callback_data="lecture1_module1")
    await message.answer(text, parse_mode="HTML", reply_markup=builder.as_markup())
