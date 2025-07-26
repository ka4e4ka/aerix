import asyncio
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from handlers import start, menu, payment, lectures, support


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Register handlers
    dp.include_routers(
        start.router,
        menu.router,
        payment.router,
        lectures.router,
        support.router
    )

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
