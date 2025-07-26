from aiogram import Router, types
from keyboards.lectures import lectures_kb
from config import DB_PATH
import aiosqlite

router = Router()

@router.message(lambda msg: msg.text == "🟡 Безкоштовна лекція")
async def free_lecture(message: types.Message):
    await message.answer(
        "Безкоштовна лекція: Встув до AI\n\nКороткий опис лекції...",
        reply_markup=lectures_kb(free=True)
    )
    await message.answer_document(open("data/lectures/1_intro.pdf", "rb"))

@router.message(lambda msg: msg.text.startswith("Відкрити лекцію"))
async def paid_lecture(message: types.Message):
    user_id = message.from_user.id
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute("SELECT payment_status, current_lecture FROM users WHERE id = ?", (user_id,))
        row = await cur.fetchone()
        if not row or row[0] != "paid":
            await message.answer("Курс ще не сплачений. Будь-ласка оплатіть для доступу до курсу.")
            return
        num = row[1] or 1
        pdf_path = f"data/lectures/{num}_lecture.pdf"
        await message.answer(
            f"Лекція {num}: [назва]\n\nОпис...",
            reply_markup=lectures_kb(num=num)
        )
        await message.answer_document(open(pdf_path, "rb"))
        # Add logic for increase current_lecture в БД
