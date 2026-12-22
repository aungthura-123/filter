from datetime import datetime, timezone
from time import time

from pymongo import AsyncMongoClient

from filterbot import config, logger


class MongoDB:
    def __init__(self):
        self.mongo = AsyncMongoClient(
            config.MONGO_URL, serverSelectionTimeoutMS=12500
        )
        self.db = self.mongo[config.DB_NAME]

        self.cache = self.db.cache

        self.chats: set[int] = set()
        self.chatsdb = self.db.chats

        self.users: set[int] = set()
        self.usersdb = self.db.users

        self.filtersdb = self.db.filters

    async def connect(self) -> None:
        """Connect to MongoDB, ensure indexes and load cached lists."""
        try:
            start = time()
            await self.mongo.admin.command("ping")
            logger.info(f"Database connection successful. ({time() - start:.2f}s)")
            await self.create_indexes()
            await self.load_cache()
        except Exception as e:
            raise SystemExit(
                f"Database connection failed: {type(e).__name__}: {e}"
            ) from e

    async def close(self) -> None:
        await self.mongo.close()
        logger.info("Database connection closed.")

    async def create_indexes(self) -> None:
        await self.filtersdb.create_index(
            [("chat_id", 1), ("keyword", 1)], unique=True
        )
        await self.filtersdb.create_index("chat_id")
        logger.info("Database indexes ensured.")

    async def load_cache(self) -> None:
        await self.get_chats()
        await self.get_users()
        logger.info(
            f"Database cache loaded. "
            f"({len(self.chats)} chats, {len(self.users)} users)"
        )

    # SUDO METHODS
    async def add_sudo(self, user_id: int) -> None:
        await self.cache.update_one(
            {"_id": "sudoers"},
            {"$addToSet": {"user_ids": user_id}},
            upsert=True,
        )

    async def del_sudo(self, user_id: int) -> None:
        await self.cache.update_one(
            {"_id": "sudoers"},
            {"$pull": {"user_ids": user_id}},
        )

    async def get_sudoers(self) -> list[int]:
        doc = await self.cache.find_one({"_id": "sudoers"})
        return doc.get("user_ids", []) if doc else []

    # CHAT METHODS
    async def is_chat(self, chat_id: int) -> bool:
        return chat_id in self.chats

    async def add_chat(self, chat_id: int) -> None:
        if chat_id in self.chats:
            return
        await self.chatsdb.update_one(
            {"_id": chat_id},
            {"$setOnInsert": {"added_at": datetime.now(timezone.utc)}},
            upsert=True,
        )
        self.chats.add(chat_id)

    async def rm_chat(self, chat_id: int) -> None:
        self.chats.discard(chat_id)
        await self.chatsdb.delete_one({"_id": chat_id})

    async def get_chats(self) -> list[int]:
        if not self.chats:
            self.chats.update([chat["_id"] async for chat in self.chatsdb.find()])
        return list(self.chats)

    # USER METHODS
    async def is_user(self, user_id: int) -> bool:
        return user_id in self.users

    async def add_user(self, user_id: int) -> None:
        if user_id in self.users:
            return
        await self.usersdb.update_one(
            {"_id": user_id},
            {"$setOnInsert": {"added_at": datetime.now(timezone.utc)}},
            upsert=True,
        )
        self.users.add(user_id)

    async def rm_user(self, user_id: int) -> None:
        self.users.discard(user_id)
        await self.usersdb.delete_one({"_id": user_id})

    async def get_users(self) -> list[int]:
        if not self.users:
            self.users.update([user["_id"] async for user in self.usersdb.find()])
        return list(self.users)

    # FILTER METHODS
    async def add_filter(
        self,
        chat_id: int,
        keyword: str,
        media_type: str | None,
        media_id: str | None,
        text: str | None,
    ) -> bool:
        try:
            now = datetime.now(timezone.utc)
            keyword = keyword.lower()
            await self.filtersdb.update_one(
                {"chat_id": chat_id, "keyword": keyword},
                {
                    "$set": {
                        "chat_id": chat_id,
                        "keyword": keyword,
                        "media_type": media_type,
                        "media_id": media_id,
                        "text": text,
                        "updated_at": now,
                    },
                    "$setOnInsert": {"created_at": now},
                },
                upsert=True,
            )
            return True
        except Exception as e:
            logger.error(f"Error adding filter {chat_id} {keyword}: {e}")
            return False

    async def get_all_filters(self, chat_id: int) -> list[dict]:
        try:
            cursor = self.filtersdb.find(
                {"chat_id": chat_id},
                {"keyword": 1, "media_type": 1, "media_id": 1, "text": 1},
            ).sort("keyword", 1)
            return [doc async for doc in cursor]
        except Exception as e:
            logger.error(f"Error getting filters {chat_id}: {e}")
            return []

    async def delete_filter(self, chat_id: int, keyword: str) -> bool:
        try:
            result = await self.filtersdb.delete_one(
                {"chat_id": chat_id, "keyword": keyword.lower()}
            )
            return result.deleted_count > 0
        except Exception as e:
            logger.error(f"Error deleting filter {chat_id} {keyword}: {e}")
            return False

    async def delete_all_filters(self, chat_id: int) -> int:
        try:
            result = await self.filtersdb.delete_many({"chat_id": chat_id})
            return result.deleted_count
        except Exception as e:
            logger.error(f"Error deleting all filters {chat_id}: {e}")
            return 0

    async def count_filters(self) -> int:
        try:
            return await self.filtersdb.count_documents({})
        except Exception:
            return 0
