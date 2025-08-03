from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from aiogram.utils.keyboard import InlineKeyboardBuilder
from handlers.lectures import show_module
from course_structure import build_course_structure

COURSE_STRUCTURE = build_course_structure()

router = Router()

@router.message(F.text == "Курс")
async def show_course_contents(message: types.Message):
    content = "<b>📚 Зміст курсу:</b>\n"
    builder = InlineKeyboardBuilder()
    for lecture_id, lecture in COURSE_STRUCTURE.items():
        content += f"\n<b>{lecture['title']}</b>\n"
        for idx, module in enumerate(lecture["modules"]):
            num = idx + 1
            content += f"  └ Модуль {num}: {module['filename'].replace('.txt', '')}\n"
            builder.row(
                types.InlineKeyboardButton(
                    text=f"{lecture['title']} — Модуль {num}",
                    callback_data=f"goto_{lecture_id}_{idx}"
                )
            )
    await message.answer(
        content + "\n<b>Оберіть потрібний модуль кнопкою нижче 👇</b>",
        parse_mode="HTML",
        reply_markup=builder.as_markup()
    )

@router.message(F.text == "Почати курс")
async def start_course(message: types.Message, state):
    await show_module(message, "lecture1", 0)

@router.message(F.text == "Про курс")
async def about_course(message: types.Message, state: FSMContext):
    text = (
        "<b>Коротко про курс:</b>\n"
        "• Основи штучного інтелекту\n"
        "• Практичні завдання\n"
        "• Доступ до PDF-матеріалів\n"
        "• Підтримка кураторів\n"
        "Реєструйся, навчайся, запитуй!"
    )
    await message.answer(text, parse_mode="HTML")

@router.message(F.text == "Підтримка")
async def support(message: types.Message, state: FSMContext):
    await message.answer(
        "З усіх питань звертайся до нашої підтримки: @aerixbot"
    )

@router.message(F.text == "Оплатити курс")
async def pay_course(message: types.Message, state: FSMContext):
    kb = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [types.InlineKeyboardButton(text="Оплатити через WayForPay", url="https://your.wayforpay.link")]
        ]
    )
    await message.answer(
        "Для повного доступу до курсу, оплати участь за посиланням нижче 👇",
        reply_markup=kb
    )

# (Опційно) Головне меню

@router.message(F.text == "Меню")
async def show_main_menu(message):
    from utils.users import get_user
    from keyboards.main_menu import menu_for_user
    user = await get_user(message.from_user.id)
    is_paid = bool(user['is_paid']) if user else False
    finished = bool(user['finished']) if user and 'finished' in user.keys() else False
    await message.answer(
        "Головне меню:",
        reply_markup=menu_for_user(is_paid, finished)
    )
