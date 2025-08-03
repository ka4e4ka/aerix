from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def menu_for_user(is_paid: bool, finished: bool = False):
    if not is_paid:
        return ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="Про курс")],
                [KeyboardButton(text="Оплатити курс")],
                [KeyboardButton(text="Підтримка")]
            ],
            resize_keyboard=True
        )
    elif not finished:
        return ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="Почати курс")],
                [KeyboardButton(text="Підтримка")],
            ],
            resize_keyboard=True
        )
    else:
        return ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="Курс")],
                [KeyboardButton(text="Підтримка")],
            ],
            resize_keyboard=True
        )
