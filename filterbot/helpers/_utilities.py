import html
import re

from pyrogram import enums, types

from filterbot import app, config, texts


class Utilities:
    def format_uptime(self, seconds: int) -> str:
        days, rem = divmod(int(seconds), 86400)
        hours, rem = divmod(rem, 3600)
        minutes, secs = divmod(rem, 60)
        parts = []
        if days:
            parts.append(f"{days}d")
        if hours:
            parts.append(f"{hours}h")
        if minutes:
            parts.append(f"{minutes}m")
        if secs or not parts:
            parts.append(f"{secs}s")
        return " ".join(parts)

    def owner_link(self) -> str:
        if config.OWNER_USERNAME:
            url = f"https://t.me/{config.OWNER_USERNAME}"
        else:
            url = f"tg://user?id={config.OWNER_ID}"
        return f'<a href="{html.escape(url, quote=True)}">Owner</a>'

    def support_link(self) -> str:
        return (
            f'<a href="{html.escape(config.SUPPORT_CHAT, quote=True)}">'
            f"Support Group</a>"
        )

    def updates_link(self) -> str:
        return (
            f'<a href="{html.escape(config.SUPPORT_CHANNEL, quote=True)}">'
            f"Updates Channel</a>"
        )

    async def extract_user(self, msg: types.Message) -> types.User | None:
        if msg.reply_to_message:
            return msg.reply_to_message.from_user

        if msg.entities:
            for entity in msg.entities:
                if entity.type == enums.MessageEntityType.TEXT_MENTION:
                    return entity.user

        if msg.text:
            try:
                if match := re.search(r"@(\w{5,32})", msg.text):
                    return await app.get_users(match.group(0))
                if match := re.search(r"\b\d{6,15}\b", msg.text):
                    return await app.get_users(int(match.group(0)))
            except Exception:
                pass

        return None

    async def send_log(self, m: types.Message, chat: bool = False) -> None:
        if not app.logger:
            return
        try:
            user = m.from_user
            name = html.escape(user.first_name if user else "Unknown")
            username = html.escape(user.username or "None") if user else "None"
            user_id = user.id if user else "Unknown"

            if chat:
                try:
                    invite_link = m.chat.username or (
                        await app.export_chat_invite_link(m.chat.id)
                    )
                    group_link = (
                        f"https://t.me/{m.chat.username}"
                        if m.chat.username
                        else invite_link
                    )
                except Exception:
                    group_link = "None"
                await app.send_message(
                    chat_id=app.logger,
                    text=texts.LOG_CHAT.format(
                        name,
                        username,
                        user_id,
                        html.escape(m.chat.title or "Unknown"),
                        m.chat.id,
                        html.escape(str(group_link)),
                    ),
                )
            else:
                await app.send_message(
                    chat_id=app.logger,
                    text=texts.LOG_USER.format(name, user_id, username),
                )
        except Exception:
            pass

    async def send_remove_log(self, m: types.Message) -> None:
        if not app.logger:
            return
        try:
            user = m.from_user
            name = html.escape(user.first_name if user else "Unknown")
            username = html.escape(user.username or "None") if user else "None"
            user_id = user.id if user else "Unknown"
            group_link = (
                f"https://t.me/{m.chat.username}" if m.chat.username else "None"
            )
            await app.send_message(
                chat_id=app.logger,
                text=texts.LOG_CHAT_REMOVED.format(
                    name,
                    username,
                    user_id,
                    html.escape(m.chat.title or "Unknown"),
                    m.chat.id,
                    html.escape(group_link),
                ),
            )
        except Exception:
            pass

    async def log_filter(
        self,
        m: types.Message,
        action: str,
        keyword: str,
        media_type: str | None = None,
    ) -> None:
        if not app.logger or m.chat.id == app.logger:
            return
        try:
            user = m.from_user
            mention = user.mention if user else "Unknown"
            user_id = user.id if user else 0
            details = f"<b>Keyword:</b> <code>{html.escape(keyword)}</code>"
            if media_type:
                details += (
                    f"\n<b>Type:</b> <code>{html.escape(str(media_type))}</code>"
                )
            text = (
                f"<b>Filter {html.escape(action)}</b>\n\n"
                f"<b>Group:</b> {html.escape(m.chat.title or str(m.chat.id))} "
                f"(<code>{m.chat.id}</code>)\n"
                f"<b>By:</b> {mention} (<code>{user_id}</code>)\n"
                f"{details}"
            )
            await app.send_message(chat_id=app.logger, text=text)
        except Exception:
            pass
