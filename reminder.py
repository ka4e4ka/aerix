import asyncio

async def send_reminder_after_delay(bot, chat_id, delay=100):
    await asyncio.sleep(delay)
    from utils.users import get_user
    user = await get_user(chat_id)
    if user and not user["is_paid"]:
        text = (
            "<b>🤖 Цікаво про ШІ!</b>\n\n"
            "Штучний інтелект вже сьогодні допомагає тисячам людей автоматизувати рутину, "
            "знаходити нові ідеї, створювати унікальний контент і економити години праці.\n\n"
            "Не відкладай! Долучайся до майбутнього вже зараз 🚀"
        )
        from aiogram.utils.keyboard import InlineKeyboardBuilder
        kb = InlineKeyboardBuilder()
        kb.button(text="Купити курс", url="https://your.wayforpay.link")
        await bot.send_photo(
            chat_id=chat_id,
            photo="https://images.unsplash.com/photo-1506744038136-46273834b3fb?fit=crop&w=800&q=80",
            caption=text,
            parse_mode="HTML",
            reply_markup=kb.as_markup()
        )
