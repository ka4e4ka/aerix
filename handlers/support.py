from aiogram import Router, types
from config import SUPPORT_LINK

router = Router()

@router.message(lambda msg: msg.text == "🔵 Підтримка")
async def support(message: types.Message):
    await message.answer(
        f"Питання? Пиши в підтримку, ми з радістю допоможемо: {SUPPORT_LINK}"
    )
