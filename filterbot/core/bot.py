import pyrogram

from filterbot import config, logger


class Bot(pyrogram.Client):
    def __init__(self):
        super().__init__(
            name=config.SESSION_NAME,
            api_id=config.API_ID,
            api_hash=config.API_HASH,
            bot_token=config.BOT_TOKEN,
            parse_mode=pyrogram.enums.ParseMode.HTML,
            max_concurrent_transmissions=7,
            link_preview_options=pyrogram.types.LinkPreviewOptions(is_disabled=True),
        )
        self.owner = config.OWNER_ID
        self.logger = config.LOGGER_ID
        self.sudoers = pyrogram.filters.user(self.owner)

    async def boot(self):
        await super().start()
        self.id = self.me.id
        self.name = self.me.first_name
        self.username = self.me.username
        self.mention = self.me.mention

        if self.logger:
            try:
                await self.send_message(self.logger, "Bot Started")
                member = await self.get_chat_member(self.logger, self.id)
            except Exception as ex:
                raise SystemExit(
                    f"Bot has failed to access the log group: {self.logger}\n"
                    f"Reason: {ex}"
                ) from ex

            if member.status not in (
                pyrogram.enums.ChatMemberStatus.ADMINISTRATOR,
                pyrogram.enums.ChatMemberStatus.OWNER,
            ):
                raise SystemExit(
                    "Please promote the bot as an admin in logger group."
                )
        else:
            logger.warning(
                "LOGGER_ID is not set; log group notifications are disabled."
            )

        try:
            await self.set_bot_commands(
                [
                    pyrogram.types.BotCommand("start", "Start the bot"),
                    pyrogram.types.BotCommand("help", "Show help"),
                    pyrogram.types.BotCommand("ping", "Check latency and uptime"),
                    pyrogram.types.BotCommand("stats", "Show bot stats"),
                    pyrogram.types.BotCommand("filter", "Add a group filter"),
                    pyrogram.types.BotCommand("filters", "List group filters"),
                    pyrogram.types.BotCommand("stopfilter", "Remove a group filter"),
                    pyrogram.types.BotCommand(
                        "stopallfilters", "Remove all filters in this group"
                    ),
                    pyrogram.types.BotCommand("sudolist", "Show owner and sudo users"),
                ]
            )
        except Exception as ex:
            logger.warning(f"Could not set bot commands: {ex}")

        logger.info(f"Bot started as @{self.username}")

    async def exit(self):
        await super().stop()
        logger.info("Bot stopped.")
