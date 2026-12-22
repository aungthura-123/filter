import random
import time

import psutil
from pyrogram import types
from pyrogram.raw.functions import Ping

from filterbot import app, boot, config, texts
from filterbot.helpers import buttons, utils
from filterbot.helpers._commands import cmd


@app.on_message(cmd(["ping", "alive"]))
async def _ping(_, m: types.Message):
    start = time.time()
    sent = await m.reply_text(texts.PINGING)
    reply_ms = (time.time() - start) * 1000

    latency = reply_ms
    try:
        ping_start = time.time()
        await app.invoke(Ping(ping_id=random.randint(1, 2**31 - 1)))
        latency = (time.time() - ping_start) * 1000
    except Exception:
        pass
    latency = round(latency, 2)

    uptime = utils.format_uptime(int(time.time() - boot))
    text = texts.PING_PONG.format(
        latency=latency,
        uptime=uptime,
        cpu=psutil.cpu_percent(interval=0),
        ram=psutil.virtual_memory().percent,
        disk=psutil.disk_usage("/").percent,
    )
    markup = buttons.ping_markup()

    try:
        await sent.edit_media(
            media=types.InputMediaPhoto(
                media=config.PING_IMG,
                caption=text,
            ),
            reply_markup=markup,
        )
    except Exception:
        try:
            await sent.edit_text(text, reply_markup=markup)
        except Exception:
            await m.reply_text(text, reply_markup=markup)
