import html
import re

from pyrogram import filters, types
from pyrogram.enums import ParseMode
from pyrogram.types import LinkPreviewOptions

from filterbot import app, db, texts
from filterbot.helpers import utils
from filterbot.helpers._admins import is_admin, is_bot_admin
from filterbot.helpers._commands import cmd

_filters_cache: dict[int, dict[str, dict]] = {}
_cache_loaded: set[int] = set()


def _text_html(value) -> str:
    if value is None:
        return ""
    return value.html if hasattr(value, "html") else str(value)


async def _load_filters_to_cache(chat_id: int):
    filters_list = await db.get_all_filters(chat_id)
    _filters_cache[chat_id] = {
        f["keyword"].lower(): {
            "text": f.get("text"),
            "media_type": f.get("media_type"),
            "media_id": f.get("media_id"),
        }
        for f in filters_list
    }
    _cache_loaded.add(chat_id)


def _add_to_cache(
    chat_id: int,
    keyword: str,
    text: str | None,
    media_type: str | None,
    media_id: str | None,
):
    if chat_id not in _filters_cache:
        _filters_cache[chat_id] = {}
    _filters_cache[chat_id][keyword.lower()] = {
        "text": text,
        "media_type": media_type,
        "media_id": media_id,
    }


def _remove_from_cache(chat_id: int, keyword: str):
    if chat_id in _filters_cache:
        _filters_cache[chat_id].pop(keyword.lower(), None)


def _clear_cache(chat_id: int):
    _filters_cache.pop(chat_id, None)
    _cache_loaded.discard(chat_id)


async def _ensure_cache(chat_id: int):
    if chat_id not in _cache_loaded:
        await _load_filters_to_cache(chat_id)


@app.on_message(cmd(["filter", "addfilter"]) & filters.group, group=0)
async def filter_command(_, message: types.Message):
    chat_id = message.chat.id
    user_id = message.from_user.id if message.from_user else None

    if not await is_admin(chat_id, user_id):
        await message.reply_text(
            texts.ONLY_ADMINS_FILTER, parse_mode=ParseMode.HTML
        )
        return

    if not await is_bot_admin(chat_id):
        await message.reply_text(
            texts.PROMOTE_ME_FIRST, parse_mode=ParseMode.HTML
        )
        return

    raw_text = str(message.text or "")
    parts = raw_text.split(maxsplit=2)
    if len(parts) < 2:
        await message.reply_text(texts.FILTER_USAGE, parse_mode=ParseMode.HTML)
        return

    keyword = parts[1].lower().strip()
    if not keyword:
        await message.reply_text(texts.KEYWORD_EMPTY, parse_mode=ParseMode.HTML)
        return

    media_type = None
    media_id = None
    text = None

    if message.reply_to_message:
        replied = message.reply_to_message
        if replied.photo:
            media_type = "photo"
            media_id = replied.photo.file_id
            text = _text_html(replied.caption) or None
        elif replied.video:
            media_type = "video"
            media_id = replied.video.file_id
            text = _text_html(replied.caption) or None
        elif replied.animation:
            media_type = "animation"
            media_id = replied.animation.file_id
            text = _text_html(replied.caption) or None
        elif replied.sticker:
            media_type = "sticker"
            media_id = replied.sticker.file_id
            text = None
        elif replied.text:
            text = _text_html(replied.text)
        else:
            await message.reply_text(
                texts.UNSUPPORTED_FILTER_MEDIA, parse_mode=ParseMode.HTML
            )
            return

    elif len(parts) >= 3:
        prefix_match = re.match(r"^\S+\s+\S+\s+", raw_text, flags=re.DOTALL)
        prefix_len = (
            prefix_match.end()
            if prefix_match
            else len(parts[0]) + 1 + len(parts[1]) + 1
        )
        raw_html = _text_html(message.text)
        if raw_html.startswith(raw_text[:prefix_len]):
            text = raw_html[prefix_len:].strip()
        else:
            text = html.escape(parts[2].strip(), quote=False)
        if not text:
            await message.reply_text(
                texts.FILTER_PROVIDE_REPLY, parse_mode=ParseMode.HTML
            )
            return

    else:
        await message.reply_text(
            texts.FILTER_PROVIDE_REPLY, parse_mode=ParseMode.HTML
        )
        return

    success = await db.add_filter(
        chat_id=chat_id,
        keyword=keyword,
        media_type=media_type,
        media_id=media_id,
        text=text,
    )
    if success:
        _add_to_cache(chat_id, keyword, text, media_type, media_id)
        await message.reply_text(
            texts.FILTER_SAVED.format(keyword=html.escape(keyword)),
            parse_mode=ParseMode.HTML,
        )
        await utils.log_filter(message, "Added", keyword, media_type or "text")
        await message.stop_propagation()
    else:
        await message.reply_text(
            texts.FILTER_SAVE_FAILED, parse_mode=ParseMode.HTML
        )
        await message.stop_propagation()


@app.on_message(cmd("filters") & filters.group, group=0)
async def filters_list_command(_, message: types.Message):
    chat_id = message.chat.id

    await _ensure_cache(chat_id)
    chat_filters = _filters_cache.get(chat_id, {})

    if not chat_filters:
        await message.reply_text(
            texts.NO_ACTIVE_FILTERS, parse_mode=ParseMode.HTML
        )
        return

    keywords = sorted(chat_filters.keys())
    keyword_list = "\n".join(
        [f"- <code>{html.escape(kw)}</code>" for kw in keywords]
    )
    await message.reply_text(
        texts.FILTERS_LIST.format(keywords=keyword_list),
        parse_mode=ParseMode.HTML,
    )


@app.on_message(
    cmd(["stopfilter", "rmfilter", "unfilter"]) & filters.group, group=0
)
async def stopfilter_command(_, message: types.Message):
    chat_id = message.chat.id
    user_id = message.from_user.id if message.from_user else None

    if not await is_admin(chat_id, user_id):
        await message.reply_text(
            texts.ONLY_ADMINS_REMOVE_FILTER, parse_mode=ParseMode.HTML
        )
        return

    parts = (message.text or "").split(maxsplit=1)
    if len(parts) < 2 or not parts[1].strip():
        await message.reply_text(
            texts.FILTER_KEYWORD_MISSING, parse_mode=ParseMode.HTML
        )
        return

    keyword = parts[1].lower().strip()

    await _ensure_cache(chat_id)
    chat_filters = _filters_cache.get(chat_id, {})

    if keyword not in chat_filters:
        await message.reply_text(
            texts.FILTER_NOT_FOUND.format(keyword=html.escape(keyword)),
            parse_mode=ParseMode.HTML,
        )
        return

    success = await db.delete_filter(chat_id, keyword)
    if success:
        _remove_from_cache(chat_id, keyword)
        await message.reply_text(
            texts.FILTER_REMOVED.format(keyword=html.escape(keyword)),
            parse_mode=ParseMode.HTML,
        )
        await utils.log_filter(message, "Removed", keyword)
        await message.stop_propagation()
    else:
        await message.reply_text(
            texts.FILTER_REMOVE_FAILED, parse_mode=ParseMode.HTML
        )
        await message.stop_propagation()


@app.on_message(cmd("stopallfilters") & filters.group, group=0)
async def stop_all_filters_command(_, message: types.Message):
    chat_id = message.chat.id
    user_id = message.from_user.id if message.from_user else None

    if not await is_admin(chat_id, user_id):
        await message.reply_text(
            texts.ONLY_ADMINS_REMOVE_FILTER, parse_mode=ParseMode.HTML
        )
        return

    await _ensure_cache(chat_id)
    chat_filters = _filters_cache.get(chat_id, {})

    if not chat_filters:
        await message.reply_text(
            texts.NO_ACTIVE_FILTERS, parse_mode=ParseMode.HTML
        )
        return

    deleted = await db.delete_all_filters(chat_id)
    _clear_cache(chat_id)

    await message.reply_text(
        texts.ALL_FILTERS_REMOVED.format(count=deleted),
        parse_mode=ParseMode.HTML,
    )
    await utils.log_filter(message, "All Removed", "*")
    await message.stop_propagation()


@app.on_message(filters.group & filters.text & ~filters.me, group=2)
async def filter_trigger(_, message: types.Message):
    chat_id = message.chat.id

    await _ensure_cache(chat_id)

    chat_filters = _filters_cache.get(chat_id)
    if not chat_filters:
        return

    msg_text = message.text.lower() if message.text else ""
    if not msg_text:
        return

    matched_filter = None
    for keyword, filter_data in chat_filters.items():
        if (
            keyword == msg_text
            or msg_text.startswith(keyword + " ")
            or msg_text.endswith(" " + keyword)
            or (" " + keyword + " ") in msg_text
        ):
            matched_filter = filter_data
            break

    if not matched_filter:
        return

    text = matched_filter.get("text")
    media_type = matched_filter.get("media_type")
    media_id = matched_filter.get("media_id")

    try:
        if media_type and media_id:
            if media_type == "photo":
                await message.reply_photo(
                    photo=media_id,
                    caption=text,
                    parse_mode=ParseMode.HTML,
                )
            elif media_type == "video":
                await message.reply_video(
                    video=media_id,
                    caption=text,
                    parse_mode=ParseMode.HTML,
                )
            elif media_type == "animation":
                await message.reply_animation(
                    animation=media_id,
                    caption=text,
                    parse_mode=ParseMode.HTML,
                )
            elif media_type == "sticker":
                await message.reply_sticker(sticker=media_id)
        elif text:
            await message.reply_text(
                text=text,
                parse_mode=ParseMode.HTML,
                link_preview_options=LinkPreviewOptions(is_disabled=True),
            )
    except Exception:
        pass
