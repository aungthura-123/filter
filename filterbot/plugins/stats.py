import os
import platform
import sys

import psutil
from pyrogram import __version__, types

from filterbot import app, config, db, texts
from filterbot.helpers._commands import cmd
from filterbot.plugins import all_modules


@app.on_message(cmd(["stats"]))
async def _stats(_, m: types.Message):
    sent = None
    if config.PING_IMG:
        try:
            sent = await m.reply_photo(
                photo=config.PING_IMG,
                caption=texts.STATS_FETCHING,
            )
        except Exception:
            sent = None
    if sent is None:
        sent = await m.reply_text(texts.STATS_FETCHING)

    pid = os.getpid()
    chats = await db.get_chats()
    users = await db.get_users()
    total_filters = await db.count_filters()

    text = texts.STATS_USER.format(
        bot_name=app.name,
        sudoers=len(app.sudoers),
        chats=len(chats),
        users=len(users),
        filters=total_filters,
    )

    if m.from_user and m.from_user.id in app.sudoers:
        process = psutil.Process(pid)
        storage = psutil.disk_usage("/")
        text += texts.STATS_SUDO.format(
            modules=len(all_modules),
            platform=platform.system(),
            ram_mb=process.memory_info().rss / 1024**2,
            ram_total=round(psutil.virtual_memory().total / (1024.0**3)),
            cpu=process.cpu_percent(interval=1.0),
            cores=psutil.cpu_count(),
            storage_used=storage.used / (1024.0**3),
            storage_total=storage.total / (1024.0**3),
            python=sys.version.split()[0],
            pyrogram=__version__,
        )

    try:
        if getattr(sent, "photo", None):
            await sent.edit_caption(text)
        else:
            await sent.edit_text(text)
    except Exception:
        try:
            await m.reply_text(text)
        except Exception:
            pass
