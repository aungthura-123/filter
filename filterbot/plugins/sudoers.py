from pyrogram import filters, types

from filterbot import app, db, texts
from filterbot.helpers import utils
from filterbot.helpers._commands import cmd


@app.on_message(cmd(["addsudo", "delsudo", "rmsudo"]) & filters.user(app.owner))
async def _sudo(_, m: types.Message):
    user = await utils.extract_user(m)
    if not user:
        return await m.reply_text(texts.USER_NOT_FOUND)

    if m.command[0] == "addsudo":
        if user.id in app.sudoers:
            return await m.reply_text(
                texts.SUDO_ALREADY.format(user.mention)
            )

        app.sudoers.add(user.id)
        await db.add_sudo(user.id)
        await m.reply_text(texts.SUDO_ADDED.format(user.mention))
    else:
        if user.id == app.owner:
            return await m.reply_text(texts.SUDO_OWNER_CANT_REMOVE)
        if user.id not in app.sudoers:
            return await m.reply_text(texts.SUDO_NOT.format(user.mention))

        app.sudoers.discard(user.id)
        await db.del_sudo(user.id)
        await m.reply_text(texts.SUDO_REMOVED.format(user.mention))


@app.on_message(cmd(["listsudo", "sudolist"]))
async def _listsudo(_, m: types.Message):
    sent = await m.reply_text(texts.SUDO_FETCHING)

    owner_mention = f"<code>{app.owner}</code>"
    try:
        owner_user = await app.get_users(app.owner)
        owner_mention = owner_user.mention
    except Exception:
        pass

    txt = texts.SUDO_OWNER.format(owner_mention)
    sudoers = await db.get_sudoers()
    if sudoers:
        txt += texts.SUDO_USERS

    for user_id in sudoers:
        if user_id == app.owner:
            continue
        try:
            user = await app.get_users(user_id)
            txt += f"\n- {user.mention}"
        except Exception:
            txt += f"\n- <code>{user_id}</code>"

    await sent.edit_text(txt)
