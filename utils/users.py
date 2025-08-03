import aiosqlite

DB_PATH = "data/database.db"

async def get_user(user_id):
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cur = await db.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
        return await cur.fetchone()

async def add_or_update_user(
    user_id, name=None, phone=None, email=None,
    occupation=None, ai_percent=None, learn_time=None
):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            INSERT INTO users (
                user_id, name, phone, email, occupation, ai_percent, learn_time
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                name=excluded.name,
                phone=excluded.phone,
                email=excluded.email,
                occupation=excluded.occupation,
                ai_percent=excluded.ai_percent,
                learn_time=excluded.learn_time,
                updated_at=CURRENT_TIMESTAMP
        """, (user_id, name, phone, email, occupation, ai_percent, learn_time))
        await db.commit()

async def set_paid(user_id):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("UPDATE users SET is_paid=1, updated_at=CURRENT_TIMESTAMP WHERE user_id = ?", (user_id,))
        await db.commit()

async def set_user_finished(user_id):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("UPDATE users SET finished=1 WHERE user_id=?", (user_id,))
        await db.commit()