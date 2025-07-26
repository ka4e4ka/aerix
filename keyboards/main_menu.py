from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def main_menu_kb():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🟢 Сплатити курс")],
            [KeyboardButton(text="🟡 Безкоштовна лекція")],
            [KeyboardButton(text="🔵 Підтримка")],
        ],
        resize_keyboard=True
    )
