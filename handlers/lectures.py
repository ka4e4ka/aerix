from aiogram import Router, types, F
from aiogram.utils.keyboard import InlineKeyboardBuilder
from course_structure import build_course_structure
from utils.users import set_user_finished, get_user
from keyboards.main_menu import menu_for_user

COURSE_STRUCTURE = build_course_structure()
router = Router()

async def show_module(message, lecture_id, module_idx):
    lectures = list(COURSE_STRUCTURE.keys())
    current_lecture_idx = lectures.index(lecture_id)
    modules = COURSE_STRUCTURE[lecture_id]["modules"]
    module = modules[module_idx]
    with open(module["path"], encoding="utf-8") as f:
        text = f.read()

    builder = InlineKeyboardBuilder()
    is_last_module = module_idx + 1 == len(modules)
    is_last_lecture = current_lecture_idx + 1 == len(lectures)

    if not is_last_module:
        builder.button(
            text="➡️ Далі",
            callback_data=f"goto_{lecture_id}_{module_idx+1}"
        )
    elif not is_last_lecture:
        next_lecture = lectures[current_lecture_idx + 1]
        builder.button(
            text="👉 Наступна лекція",
            callback_data=f"goto_{next_lecture}_0"
        )
    else:
        builder.button(
            text="🎉 Завершити курс",
            callback_data="finish_course"
        )

    await message.answer(
        text,
        parse_mode="HTML",
        reply_markup=builder.as_markup() if builder.buttons else None
    )

@router.callback_query(lambda c: c.data.startswith("goto_"))
async def navigate_module(callback: types.CallbackQuery):
    _, lecture_id, module_idx = callback.data.split("_")
    module_idx = int(module_idx)
    await show_module(callback.message, lecture_id, module_idx)
    await callback.answer()

@router.callback_query(lambda c: c.data == "finish_course")
async def finish_course(callback: types.CallbackQuery):
    await set_user_finished(callback.from_user.id)
    user = await get_user(callback.from_user.id)
    is_paid = bool(user['is_paid']) if user else False
    finished = bool(user['finished']) if user and 'finished' in user.keys() else False
    await callback.message.answer(
        "🎉 Вітаємо! Ви завершили курс! Тепер у меню зʼявилась кнопка <b>Курс</b> для швидкої навігації!",
        parse_mode="HTML",
        reply_markup=menu_for_user(is_paid, finished)
    )
    await callback.answer()
