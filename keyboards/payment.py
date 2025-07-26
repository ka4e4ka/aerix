from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def payment_kb():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="💳 Сплатити")],
            [KeyboardButton(text="🔙 Головне меню")],
        ],
        resize_keyboard=True
    )
