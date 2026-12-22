from pyrogram import enums, errors

from filterbot import app


async def is_admin(chat_id: int, user_id: int | None) -> bool:
    if not user_id:
        return False
    if user_id in app.sudoers:
        return True
    try:
        member = await app.get_chat_member(chat_id, user_id)
        return member.status in (
            enums.ChatMemberStatus.OWNER,
            enums.ChatMemberStatus.ADMINISTRATOR,
        )
    except errors.ChatAdminRequired:
        try:
            async for admin in app.get_chat_members(
                chat_id, filter=enums.ChatMembersFilter.ADMINISTRATORS
            ):
                if admin.user and admin.user.id == user_id:
                    return True
            return False
        except Exception:
            return False
    except Exception:
        return False


async def is_bot_admin(chat_id: int) -> bool:
    try:
        member = await app.get_chat_member(chat_id, app.id)
        return member.status in (
            enums.ChatMemberStatus.OWNER,
            enums.ChatMemberStatus.ADMINISTRATOR,
        )
    except Exception:
        return False
