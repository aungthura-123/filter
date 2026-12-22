# FilterBot

A Telegram group filter manager bot built with **Kurigram (Pyrogram fork)** and MongoDB.

It contains the group filters feature ported from Stickbot, along with a clean bot
skeleton inspired by Anonsell (sudoers, broadcast, MongoDB storage, `/ping` and
`/stats`).

## Features

- **Group filters** (ported from Stickbot)
  - `/filter <keyword> <text>` or reply to a message with text/photo/video/GIF/sticker
  - `/filters` — list active filters in the group
  - `/stopfilter <keyword>` (aliases: `/rmfilter`, `/unfilter`)
  - `/stopallfilters` — remove every filter in the group
  - Auto-replies whenever a saved keyword appears as a whole word in a group message
  - Case-insensitive matching, HTML formatting preserved for saved text
  - Only group admins (and owner/sudo users) can add or remove filters
  - Bot must be an admin in the group to add filters
  - MongoDB persistence with in-memory cache
- **Start & help**
  - `/start` with uptime/CPU/RAM/disk stats
  - Buttons for Add me, Help, Support group, Updates channel and Owner
  - Works in private chats and groups
- **Sudoers**
  - `OWNER_ID` from environment
  - `/addsudo`, `/delsudo`, `/rmsudo` (owner only)
  - `/listsudo`, `/sudolist`
  - Sudo list stored in MongoDB (`cache` collection)
- **Broadcast**
  - `/broadcast` as a reply to any message (owner/sudo only)
  - Sends to all stored groups by default
  - `-user` — also send to all stored users
  - `-nochat` — skip groups
  - `-copy` — copy the message instead of forwarding
  - Failed targets are sent as `errors.txt`
- **Monitoring**
  - `/ping` (aliases: `/ping`, `/alive`) — API latency, uptime, CPU, RAM, disk
  - `/stats` — sudo users, groups, users, filters; extra system info for sudo users
- **Database**
  - `users` collection stores every user who started the bot privately
  - `chats` collection stores every group where the bot was added or started
  - `cache` collection stores the sudoers list
  - `filters` collection stores group filters with a unique `(chat_id, keyword)` index
- **Group tracking**
  - New group/added/removed events are tracked and logged to `LOGGER_ID` if set

## Requirements

- Python 3.10+
- MongoDB database
- Telegram `API_ID`, `API_HASH` and `BOT_TOKEN`
- Bot must be admin in the log group/channel if `LOGGER_ID` is used

## Setup

```bash
git clone <your-repo-url> FilterBot
cd FilterBot
python3 -m venv venv
source venv/bin/activate
pip install -U -r requirements.txt
cp .env.example .env
# edit .env with your values
python3 -m filterbot
```

Or with the start script:

```bash
bash start
```

### MongoDB Atlas

This bot works with MongoDB Atlas out of the box (the `srv` extra is included
in `requirements.txt` for `mongodb+srv://` URLs).

1. Create a free cluster on https://www.mongodb.com/cloud/atlas
2. Create a database user and note the username/password
3. In **Network Access**, allow your VPS IP (or `0.0.0.0/0` if the IP changes)
4. Put the connection string in `.env`:

```env
MONGO_URL=mongodb+srv://USERNAME:PASSWORD@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
MONGO_DB=FilterBot
```

URL-encode special characters in the password (for example `@` becomes `%40`).

On startup the bot automatically creates these collections/indexes in
`MONGO_DB`: `users`, `chats`, `cache` (sudoers) and `filters` (with a unique
`(chat_id, keyword)` index). Filters added with `/filter` are saved there
immediately and cached in memory for fast auto-replies.

### Environment variables

| Variable | Required | Description |
| --- | --- | --- |
| `API_ID` | Yes | Telegram API ID from https://my.telegram.org/apps |
| `API_HASH` | Yes | Telegram API hash |
| `BOT_TOKEN` | Yes | Bot token from @BotFather |
| `MONGO_URL` | Yes | MongoDB / MongoDB Atlas connection URL (`mongodb+srv://...`) |
| `MONGO_DB` | No | Database name (default: `FilterBot`) |
| `OWNER_ID` | Yes | Owner Telegram user ID |
| `OWNER_USERNAME` | No | Owner username without `@` (used for Owner button) |
| `LOGGER_ID` | No | Log group/channel ID (alias: `LOG_GROUP_ID`) |
| `SUPPORT_CHAT` | No | Support group invite link |
| `SUPPORT_CHANNEL` | No | Updates channel link |
| `START_IMG` | No | Image URL for `/start` |
| `PING_IMG` | No | Image URL for `/ping` and `/stats` |
| `SESSION_NAME` | No | Session file name (default: `FilterBot`) |

## Commands

### General

| Command | Description |
| --- | --- |
| `/start` | Start the bot and show support/updates/owner buttons |
| `/help` | Show command help |
| `/ping` / `/alive` | Latency, uptime and system usage |
| `/stats` | Bot stats (extra system stats for sudo users) |
| `/sudolist` / `/listsudo` | Show owner and sudo users |

### Filters (group admins)

| Command | Description |
| --- | --- |
| `/filter <keyword> <text>` | Save a text filter |
| `/filter <keyword>` (reply) | Save replied text/photo/video/GIF/sticker as a filter |
| `/filters` | List active filters in the group |
| `/stopfilter <keyword>` / `/rmfilter` / `/unfilter` | Delete one filter |
| `/stopallfilters` | Delete all filters in the group |

### Owner / sudo

| Command | Description |
| --- | --- |
| `/addsudo` | Add sudo user (reply, user ID or username) |
| `/delsudo` / `/rmsudo` | Remove sudo user |
| `/broadcast` (reply) | Broadcast to all stored groups |
| `/broadcast -user` | Also broadcast to stored users |
| `/broadcast -copy` | Copy message instead of forwarding |
| `/broadcast -nochat` | Skip groups |

Example: `/broadcast -user -copy`

## Deployment

- **Docker**

```bash
docker build -t filterbot .
docker run --env-file .env filterbot
```

- **Heroku**: `Procfile` and `heroku.yml` are included.

## Credits

- Filter feature logic ported from **Stickbot** (`itzmarwin/Stickbot`)
- Sudoers, broadcast, MongoDB structure, `/ping` and `/stats` patterns inspired by
  **Anonsell** (`Aditya-Sh4rma/Anonsell`)
