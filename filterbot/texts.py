BTN_ADD_ME = "ᴀᴅᴅ ᴍᴇ ᴛᴏ ʏᴏᴜʀ ɢʀᴏᴜᴘ"
BTN_HELP = "ʜᴇʟᴘ"
BTN_SUPPORT = "ꜱᴜᴘᴘᴏʀᴛ"
BTN_UPDATES = "ᴜᴘᴅᴀᴛᴇꜱ"
BTN_OWNER = "ᴏᴡɴᴇʀ"

START_PM = (
    "<blockquote><b>────「 {bot_name} 」────</b></blockquote>\n"
    "<blockquote><b>Hola {user}!</b></blockquote>\n"
    "<blockquote><b>I am a group filter manager bot. Save auto-replies "
    "for keywords, manage groups and broadcast messages.</b>\n"
    "➖➖➖➖➖➖➖➖➖➖➖➖➖\n"
    "<b>➥ Uptime:</b> {uptime}\n"
    "<b>➥ CPU Load:</b> <code>{cpu}%</code>\n"
    "<b>➥ RAM Usage:</b> <code>{ram}%</code>\n"
    "<b>➥ Storage Used:</b> <code>{disk}%</code>\n"
    "➖➖➖➖➖➖➖➖➖➖➖➖➖\n"
    "<b>➥ Support Group:</b> {support}\n"
    "<b>➥ Updates Channel:</b> {updates}\n"
    "<b>➥ Owner:</b> {owner}\n"
    "➖➖➖➖➖➖➖➖➖➖➖➖➖\n"
    "<b>Click Help to see all available commands.</b></blockquote>"
)

START_GP = (
    "Hey,\n"
    "This is <b>{bot_name}</b>\n\n"
    "<b>A group filter manager bot — auto-reply to keywords, "
    "manage filters and broadcast messages.</b>\n\n"
    "<b>Support Group:</b> {support}\n"
    "<b>Updates Channel:</b> {updates}\n"
    "<b>Owner:</b> {owner}"
)

HELP_TEXT = (
    "<u><b>Available commands</b></u>\n\n"
    "<b>General</b>\n"
    "/start — Start the bot\n"
    "/help — Show this help menu\n"
    "/ping — Check bot latency and uptime\n"
    "/stats — Show bot stats\n"
    "/sudolist — Show owner and sudo users\n\n"
    "<b>Filters (group admins)</b>\n"
    "/filter &lt;keyword&gt; &lt;text&gt; — Add a text filter\n"
    "/filter &lt;keyword&gt; (reply to a message) — Save text, photo, "
    "video, GIF or sticker as a filter\n"
    "/filters — List active filters in this group\n"
    "/stopfilter &lt;keyword&gt; — Remove a filter\n"
    "/stopallfilters — Remove all filters in this group\n\n"
    "<b>Owner / Sudo</b>\n"
    "/addsudo — Add a sudo user (reply, ID or username)\n"
    "/delsudo, /rmsudo — Remove a sudo user\n"
    "/broadcast (reply to a message) — Broadcast to all groups\n"
    "Flags: <code>-user</code> include users, <code>-nochat</code> skip "
    "groups, <code>-copy</code> copy instead of forward\n"
    "<b>Example:</b> <code>/broadcast -user -copy</code>\n\n"
    "<b>Notes</b>\n"
    "• Only group admins can add or remove filters.\n"
    "• Promote the bot to admin in the group before adding filters.\n"
    "• Filters are case-insensitive and match whole words."
)

PINGING = "Pinging… please wait…"
PING_PONG = (
    "<u><b>Pong!</b></u>\n\n"
    "<b>Latency:</b> <code>{latency}ms</code>\n\n"
    "<b>Uptime:</b> {uptime}\n"
    "<b>CPU:</b> <code>{cpu}%</code>\n"
    "<b>RAM:</b> <code>{ram}%</code>\n"
    "<b>Disk:</b> <code>{disk}%</code>"
)

STATS_FETCHING = "Fetching stats..."
STATS_USER = (
    "<u><b>{bot_name} stats</b></u>\n\n"
    "<b>Sudo users:</b> {sudoers}\n"
    "<b>Groups / chats:</b> {chats}\n"
    "<b>Users:</b> {users}\n"
    "<b>Active filters:</b> {filters}"
)
STATS_SUDO = (
    "\n\n<b>Modules:</b> {modules}\n"
    "<b>Platform:</b> {platform}\n"
    "<b>RAM usage:</b> <code>{ram_mb:.2f}MB | {ram_total}GB</code>\n"
    "<b>CPU usage:</b> <code>{cpu}% ({cores} cores)</code>\n"
    "<b>Storage:</b> <code>{storage_used:.2f}GB | {storage_total:.2f}GB</code>\n\n"
    "<b>Python:</b> <code>v{python}</code>\n"
    "<b>Kurigram (Pyrogram):</b> <code>v{pyrogram}</code>"
)

SUDO_ALREADY = "{0} is already a sudo user."
SUDO_ADDED = "Added {0} to the sudo users list."
SUDO_NOT = "{0} is not a sudo user."
SUDO_REMOVED = "Removed {0} from the sudo users list."
SUDO_OWNER_CANT_REMOVE = "The owner cannot be removed from the sudo users list."
SUDO_FETCHING = "Fetching sudo users list..."
SUDO_OWNER = "<u><b>Owner:</b></u>\n- {0}\n\n"
SUDO_USERS = "<u><b>Sudo users:</b></u>"
USER_NOT_FOUND = (
    "Reply to a user's message or provide a user ID/username."
)

GCAST_USAGE = "Reply to a message to broadcast it."
GCAST_ACTIVE = "Please wait for the ongoing broadcast to finish."
GCAST_START = "Broadcasting started."
GCAST_END = "Broadcasted the message to {0} groups and {1} users."

ONLY_ADMINS_FILTER = "Only admins can add filters."
ONLY_ADMINS_REMOVE_FILTER = "Only admins can remove filters."
PROMOTE_ME_FIRST = "<b>Please promote me to admin first.</b>"
FILTER_USAGE = (
    "Add a filter with /filter &lt;keyword&gt; &lt;reply&gt; or reply to "
    "a message using /filter &lt;keyword&gt;."
)
KEYWORD_EMPTY = "Keyword cannot be empty."
UNSUPPORTED_FILTER_MEDIA = (
    "This media type is not supported as a filter. Try again with: "
    "Text, Photo, Video, GIF or Sticker."
)
FILTER_PROVIDE_REPLY = (
    "<b>Please provide a reply message.</b>\n"
    "Either write text after keyword or reply to a message."
)
FILTER_SAVED = "Filter <code>{keyword}</code> saved successfully!"
FILTER_SAVE_FAILED = "Failed to save filter. Please try again."
NO_ACTIVE_FILTERS = "No active filters in this group."
FILTERS_LIST = "<b>Active filters:</b>\n\n{keywords}"
FILTER_KEYWORD_MISSING = "You forgot the filter keyword."
FILTER_NOT_FOUND = "No filter found for <code>{keyword}</code>."
FILTER_REMOVED = "Filter <code>{keyword}</code> removed successfully!"
FILTER_REMOVE_FAILED = "Failed to remove filter. Please try again."
ALL_FILTERS_REMOVED = "All <b>{count}</b> filters removed successfully!"

LOG_CHAT = (
    "<b>ʙᴏᴛ ᴀᴅᴅᴇᴅ ᴛᴏ ɴᴇᴡ ɢʀᴏᴜᴘ</b>\n\n"
    "<b>ᴀᴅᴅᴇᴅ ʙʏ:</b> {0}\n"
    "<b>ᴜsᴇʀɴᴀᴍᴇ:</b> @{1}\n"
    "<b>ᴜsᴇʀ ɪᴅ:</b> {2}\n\n"
    "<b>ɢʀᴏᴜᴘ ɴᴀᴍᴇ:</b> {3}\n"
    "<b>ɢʀᴏᴜᴘ ɪᴅ:</b> {4}\n"
    "<b>ɢʀᴏᴜᴘ ʟɪɴᴋ:</b> {5}"
)
LOG_CHAT_REMOVED = (
    "<b>ʙᴏᴛ ʀᴇᴍᴏᴠᴇᴅ ꜰʀᴏᴍ ɢʀᴏᴜᴘ</b>\n\n"
    "<b>ʀᴇᴍᴏᴠᴇᴅ ʙʏ:</b> {0}\n"
    "<b>ᴜsᴇʀɴᴀᴍᴇ:</b> @{1}\n"
    "<b>ᴜsᴇʀ ɪᴅ:</b> {2}\n\n"
    "<b>ɢʀᴏᴜᴘ ɴᴀᴍᴇ:</b> {3}\n"
    "<b>ɢʀᴏᴜᴘ ɪᴅ:</b> {4}\n"
    "<b>ɢʀᴏᴜᴘ ʟɪɴᴋ:</b> {5}"
)
LOG_USER = (
    "{0} ᴊᴜsᴛ sᴛᴀʀᴛᴇᴅ ᴛʜᴇ ʙᴏᴛ.\n\n"
    "<b>ᴜsᴇʀ ɪᴅ :</b> {1}\n"
    "<b>ᴜsᴇʀɴᴀᴍᴇ :</b> @{2}"
)
