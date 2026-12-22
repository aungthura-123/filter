from os import getenv

from dotenv import load_dotenv

load_dotenv()


class Config:
    def __init__(self):
        self.API_ID = int(getenv("API_ID", 0) or 0)
        self.API_HASH = getenv("API_HASH")

        self.BOT_TOKEN = getenv("BOT_TOKEN")
        self.MONGO_URL = getenv("MONGO_URL")
        self.DB_NAME = getenv("MONGO_DB") or getenv("DATABASE_NAME") or "FilterBot"

        self.LOGGER_ID = int(getenv("LOGGER_ID") or getenv("LOG_GROUP_ID") or 0)
        self.OWNER_ID = int(getenv("OWNER_ID", 0) or 0)
        self.OWNER_USERNAME = (getenv("OWNER_USERNAME") or "").lstrip("@") or None

        self.SUPPORT_CHAT = getenv("SUPPORT_CHAT", "https://t.me/YourSupportGroup")
        self.SUPPORT_CHANNEL = getenv("SUPPORT_CHANNEL", "https://t.me/YourUpdates")

        self.START_IMG = getenv("START_IMG", "https://files.catbox.moe/zvziwk.jpg")
        self.PING_IMG = getenv("PING_IMG", "https://files.catbox.moe/haagg2.png")
        self.SESSION_NAME = getenv("SESSION_NAME", "FilterBot")

    def check(self):
        missing = [
            var
            for var in ["API_ID", "API_HASH", "BOT_TOKEN", "MONGO_URL", "OWNER_ID"]
            if not getattr(self, var)
        ]
        if missing:
            raise SystemExit(
                f"Missing required environment variables: {', '.join(missing)}"
            )
