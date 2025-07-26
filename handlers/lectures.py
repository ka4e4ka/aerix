from aiogram import Router, types
from aiogram.utils.keyboard import InlineKeyboardBuilder
from lectures import read_lecture, LECTURES

router = Router()

def parse_buttons(text):
    """Шукає токени {{video:...}} та повертає (очищений текст, список кнопок)"""
    import re
    buttons = []
    cleaned_text = text

    # Знаходимо всі {{video:URL}}
    video_links = re.findall(r"\{\{video:(https?://[^\s\}]+)\}\}", text)
    for url in video_links:
        buttons.append({
            "text": "🎬 Відео",
            "url": url
        })
        # Прибрати токен з тексту, можна замінити на щось інше
        cleaned_text = cleaned_text.replace(f"{{{{video:{url}}}}}", "Дивись відео нижче:")

    # Можна додати інші типи кнопок через подібні токени

    return cleaned_text.strip(), buttons

@router.callback_query(lambda c: c.data in LECTURES)
async def lecture_module(callback: types.CallbackQuery):
    module_key = callback.data
    text = read_lecture(module_key)
    cleaned_text, buttons = parse_buttons(text)  # якщо використовуєш parse_buttons

    builder = InlineKeyboardBuilder()
    # Кнопки з тексту
    for btn in buttons:
        builder.button(text=btn["text"], url=btn["url"])

    info = LECTURES[module_key]
    if "next" in info:
        builder.button(
            text="➡️ Далі",
            callback_data=info["next"]
        )
    if "next_lecture" in info:
        builder.button(
            text="👉 Наступна лекція",
            callback_data=info["next_lecture"]
        )
    if info.get("course") == "lecture_finish":
        # Додаємо кнопки для повторення лекцій/модулів
        for key, value in LECTURES.items():
            if "file" in value and key != "lecture_finish":
                # Виводимо тільки перші модулі, або роби як тобі зручно
                if key.endswith("_module1"):
                    label = f"Лекція {key[7]}: Модуль 1"
                    builder.button(text=label, callback_data=key)
        # Можеш зробити повний список усіх модулів
    else:
        # Якщо це не lecture_finish, додаємо кнопку "Завершити курс" після останньої лекції
        last_module = not ("next" in info or "next_lecture" in info)
        if last_module:
            builder.button(
                text="🎉 Перейти до списку всіх лекцій",
                callback_data="lecture_finish"
            )

    await callback.message.answer(
        cleaned_text,
        parse_mode="HTML",
        reply_markup=builder.as_markup() if builder.buttons else None
    )
    await callback.answer()
