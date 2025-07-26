from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def main_menu_kb():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="💳 Сплатити курс"),
                KeyboardButton(text="🎧 Безкоштовна лекція"),
                KeyboardButton(text="🤖 Підтримка"),
            ],
            [
                KeyboardButton(text="💳 Структура курсу"),
                KeyboardButton(text="🎧 Основний курс"),
                KeyboardButton(text="🤖 Файли"),
            ]
        ],
        resize_keyboard=True
    )
