import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_TG = os.getenv("ADMIN_TG")  # TG username or id
DB_PATH = os.getenv("DB_PATH", "data/database.db")
SUPPORT_LINK = os.getenv("SUPPORT_LINK", "https://t.me/support_username")
