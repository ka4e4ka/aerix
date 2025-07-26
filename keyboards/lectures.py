from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def lectures_kb(free=False, num=1):
    buttons = []
    if free:
        buttons.append([KeyboardButton(text="⬇️ Скачати PDF")])
        buttons.append([KeyboardButton(text="🔙 Головне меню")])
    else:
        buttons.append([KeyboardButton(text=f"⬇️ Скачати PDF {num}")])
        if num < 10:
            buttons.append([KeyboardButton(text=f"Відкрити лекцію {num + 1}")])
        buttons.append([KeyboardButton(text="🔙 Головне меню")])
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)
