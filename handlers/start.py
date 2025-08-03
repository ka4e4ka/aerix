import asyncio

from aiogram import Router, types, F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from aiogram.utils.keyboard import InlineKeyboardBuilder
from utils.users import get_user, add_or_update_user
from keyboards.main_menu import menu_for_user
from reminder import send_reminder_after_delay

router = Router()

class RegisterStates(StatesGroup):
    awaiting_name = State()
    awaiting_occupation = State()
    awaiting_occupation_custom = State()
    awaiting_ai_percent = State()
    awaiting_learn_time = State()
    awaiting_contact = State()
    awaiting_email = State()

@router.message(CommandStart())
async def cmd_start(message: types.Message, state: FSMContext):
    user = await get_user(message.from_user.id)
    #await message.answer("Головне меню:", reply_markup=menu_for_user(is_paid, finished))
    if not user:
        text = (
            "👋 <b>Вітаємо в Telegram-курсі з AI!</b>\n\n"
            "Перед тим, як почати навчання, хочемо познайомитись з тобою ближче.\n"
            "Давай відповімо на кілька коротких питань!\n\n"
            "Як тебе звати? 🙂"
        )
        await message.answer(text, parse_mode="HTML")
        await state.set_state(RegisterStates.awaiting_name)
    else:
        #is_paid = bool(user['is_paid']) if user else False
        #finished = bool(user['finished']) if user and 'finished' in user.keys() else False
        await message.answer("Вітаємо у головному меню 👇", reply_markup=menu_for_user(is_paid=bool(user["is_paid"])))
        await show_course_intro(message)

@router.message(RegisterStates.awaiting_name)
async def get_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text.strip())
    kb = InlineKeyboardBuilder()
    kb.button(text="Студент", callback_data="occupation_Студент")
    kb.button(text="Фрілансер", callback_data="occupation_Фрілансер")
    kb.button(text="Не працює", callback_data="occupation_Не працює")
    kb.button(text="Своя відповідь", callback_data="occupation_custom")
    await message.answer("Чим ти займаєшся?", reply_markup=kb.as_markup())
    await state.set_state(RegisterStates.awaiting_occupation)

@router.callback_query(lambda c: c.data.startswith("occupation_"), RegisterStates.awaiting_occupation)
async def occupation_callback(callback: types.CallbackQuery, state: FSMContext):
    occ = callback.data.replace("occupation_", "")
    if occ == "custom":
        await callback.message.answer("Опиши, чим ти займаєшся:")
        await state.set_state(RegisterStates.awaiting_occupation_custom)
    else:
        await state.update_data(occupation=occ)
        await ask_ai_percent(callback.message, state)
    await callback.answer()

@router.message(RegisterStates.awaiting_occupation_custom)
async def occupation_custom(message: types.Message, state: FSMContext):
    await state.update_data(occupation=message.text.strip())
    await ask_ai_percent(message, state)

async def ask_ai_percent(message, state):
    kb = InlineKeyboardBuilder()
    kb.button(text="10%", callback_data="ai_percent_10")
    kb.button(text="20%", callback_data="ai_percent_20")
    kb.button(text="30%", callback_data="ai_percent_30")
    kb.button(text="40%", callback_data="ai_percent_40")
    await message.answer("Як ти думаєш, який відсоток роботи забирає на себе AI?", reply_markup=kb.as_markup())
    await state.set_state(RegisterStates.awaiting_ai_percent)

@router.callback_query(lambda c: c.data.startswith("ai_percent_"), RegisterStates.awaiting_ai_percent)
async def ai_percent_callback(callback: types.CallbackQuery, state: FSMContext):
    percent = int(callback.data.replace("ai_percent_", ""))
    await state.update_data(ai_percent=percent)
    if percent in [10, 20]:
        await callback.message.answer("Насправді більше 30 і ми тебе навчимо! 💪")
    else:
        await callback.message.answer("Ти думаєш у правильному напрямку, ми допоможемо досягти цієї цифри!")
    kb = InlineKeyboardBuilder()
    kb.button(text="1 день", callback_data="learn_time_1день")
    kb.button(text="1 тиждень", callback_data="learn_time_1тиждень")
    kb.button(text="1 місяць", callback_data="learn_time_1місяць")
    await callback.message.answer("Скільки, на твою думку, треба часу, щоб навчити AI виконувати твою роботу?", reply_markup=kb.as_markup())
    await state.set_state(RegisterStates.awaiting_learn_time)
    await callback.answer()

@router.callback_query(lambda c: c.data.startswith("learn_time_"), RegisterStates.awaiting_learn_time)
async def learn_time_callback(callback: types.CallbackQuery, state: FSMContext):
    time_choice = callback.data.replace("learn_time_", "")
    await state.update_data(learn_time=time_choice)
    txt = {
        "1день": "AI вже здатний вчитися дуже швидко! Ми покажемо — що реально вже сьогодні.",
        "1тиждень": "Гарна оцінка! За тиждень можна автоматизувати значну частину рутини.",
        "1місяць": "AI стає кращим з кожним місяцем. Навчишся — буде легко делегувати будь-які задачі!"
    }.get(time_choice, "")
    await callback.message.answer(txt)
    # Мотиваційне повідомлення
    await callback.message.answer(
        "Дякую за відповіді!\n\n"
        "Тепер, коли ми трохи познайомилися, саме час зробити перший крок у світ AI разом із нами! 🤖\n"
        "Залиш свої контактні дані, щоб ми могли відправити тобі доступ до курсу та матеріалів."
    )
    # Кнопка для контакту
    kb = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="Поділитись телефоном", request_contact=True)]],
        resize_keyboard=True,
        one_time_keyboard=True
    )
    await callback.message.answer("Надішли свій телефон:", reply_markup=kb)
    await state.set_state(RegisterStates.awaiting_contact)
    await callback.answer()

@router.message(F.contact, RegisterStates.awaiting_contact)
async def get_contact(message: types.Message, state: FSMContext):
    await state.update_data(phone=message.contact.phone_number)
    await message.answer("Дякую! Введи свій email:", reply_markup=ReplyKeyboardRemove())
    await state.set_state(RegisterStates.awaiting_email)

@router.message(F.text.regexp(r"[^@]+@[^@]+\.[^@]+"), RegisterStates.awaiting_email)
async def get_email(message: types.Message, state: FSMContext):
    await state.update_data(email=message.text.strip())
    # Зберігаємо все у БД
    data = await state.get_data()
    await add_or_update_user(
        message.from_user.id,
        name=data.get("name"),
        phone=data.get("phone"),
        email=data.get("email"),
        occupation=data.get("occupation"),
        ai_percent=data.get("ai_percent"),
        learn_time=data.get("learn_time")
    )
    await state.clear()
    await message.answer("🚀 Ти готовий до навчання! Далі — старт курсу.", reply_markup=menu_for_user(is_paid=False))
    await show_course_intro(message)
    await asyncio.create_task(send_reminder_after_delay(message.bot, message.chat.id))


# Стартовий екран курсу
async def show_course_intro(message: types.Message):
    text = (
        "<b>🤖 Вступ до курсу з AI</b>\n"
        "ШІ (Artificial Intelligence) — це не лише майбутнє, а вже сьогодення.\n"
        "На цьому курсі ти:\n"
        "• Дізнаєшся, як працюють нейронні мережі та алгоритми машинного навчання\n"
        "• Спробуєш створити прості AI-проєкти\n"
        "• Отримаєш практичні PDF-матеріали\n\n"
        "💳 <b>Щоб продовжити, придбайте курс</b> або зверніться в підтримку."
    )
    kb = InlineKeyboardBuilder()
    kb.button(text="Купити курс", url="https://your.wayforpay.link")
    await message.answer(text, parse_mode="HTML", reply_markup=kb.as_markup())
