from aiogram import Router, types
from keyboards.payment import payment_kb

router = Router()

@router.message(lambda msg: msg.text == "🟢 Сплатити курс")
async def pay_course(message: types.Message):
    await message.answer(
        "Для доступу до 10 лекцій необхідно сплатити 499₴.\n\nПісля оплати доступ відкриється автоматично.",
        reply_markup=payment_kb()
    )
    # Integration with LiqPay/Stripe:
