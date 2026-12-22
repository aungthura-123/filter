import html
import time

import psutil
from pyrogram import enums, filters, types

from filterbot import app, boot, config, db, texts
from filterbot.helpers import buttons, utils
from filterbot.helpers._commands import cmd


async def _help(_, message: types.Message):
    await message.reply_text(
        texts.HELP_TEXT,
        reply_markup=buttons.help_markup(),
        quote=True,
    )


@app.on_message(cmd(["start"]))
async def start(_, message: types.Message):
    if len(message.command) > 1 and message.command[1] == "help":
        return await _help(_, message)

    private = message.chat.type == enums.ChatType.PRIVATE
    support = utils.support_link()
    updates = utils.updates_link()
    owner = utils.owner_link()
    bot_name = html.escape(app.name or "FilterBot")

    if private:
        if message.from_user is None:
            return
        caption = texts.START_PM.format(
            bot_name=bot_name,
            user=message.from_user.mention,
            uptime=utils.format_uptime(int(time.time() - boot)),
            cpu=psutil.cpu_percent(interval=0),
            ram=psutil.virtual_memory().percent,
            disk=psutil.disk_usage("/").percent,
            support=support,
            updates=updates,
            owner=owner,
        )
    else:
        caption = texts.START_GP.format(
            bot_name=bot_name,
            support=support,
            updates=updates,
            owner=owner,
        )

    key = buttons.start_key(private)
    try:
        await message.reply_photo(
            photo=config.START_IMG,
            caption=caption,
            reply_markup=key,
            quote=not private,
        )
    except Exception:
        await message.reply_text(
            caption,
            reply_markup=key,
            quote=not private,
        )

    if private:
        if not await db.is_user(message.from_user.id):
            await db.add_user(message.from_user.id)
            await utils.send_log(message)
    else:
        if not await db.is_chat(message.chat.id):
            await db.add_chat(message.chat.id)
            await utils.send_log(message, True)


@app.on_message(cmd(["help"]))
async def help_command(_, message: types.Message):
    return await _help(_, message)


@app.on_message(filters.new_chat_members, group=7)
async def _new_member(_, message: types.Message):
    if not message.new_chat_members:
        return
    for member in message.new_chat_members:
        if member.id == app.id:
            if await db.is_chat(message.chat.id):
                return
            await db.add_chat(message.chat.id)
            await utils.send_log(message, True)
            return


@app.on_message(filters.left_chat_member, group=8)
async def _left_member(_, message: types.Message):
    if message.left_chat_member and message.left_chat_member.id == app.id:
        await utils.send_remove_log(message)
        await db.rm_chat(message.chat.id)
