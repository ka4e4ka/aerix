import aiosqlite
from config import DB_PATH

async def add_user(user_id, username):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "INSERT OR IGNORE INTO users (id, username, payment_status, current_lecture) VALUES (?, ?, ?, ?)",
            (user_id, username, "not_paid", 0)
        )
        await db.commit()
