import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from config import BOT_TOKEN
from handlers import start, menu, payment, lectures, support


async def main():
    storage = MemoryStorage()
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher(storage=storage)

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
