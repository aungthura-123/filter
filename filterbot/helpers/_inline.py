from pyrogram import types

from filterbot import app, config, texts


class Inline:
    def __init__(self):
        self.ikm = types.InlineKeyboardMarkup
        self.ikb = types.InlineKeyboardButton

    def _owner_url(self) -> str:
        if config.OWNER_USERNAME:
            return f"https://t.me/{config.OWNER_USERNAME}"
        return f"tg://user?id={config.OWNER_ID}"

    def start_key(self, private: bool = True) -> types.InlineKeyboardMarkup:
        rows = [
            [
                self.ikb(
                    text=texts.BTN_ADD_ME,
                    url=f"https://t.me/{app.username}?startgroup=true",
                )
            ],
            [
                self.ikb(
                    text=texts.BTN_HELP,
                    url=f"https://t.me/{app.username}?start=help",
                )
            ],
            [
                self.ikb(text=texts.BTN_SUPPORT, url=config.SUPPORT_CHAT),
                self.ikb(text=texts.BTN_UPDATES, url=config.SUPPORT_CHANNEL),
            ],
            [self.ikb(text=texts.BTN_OWNER, url=self._owner_url())],
        ]
        return self.ikm(rows)

    def help_markup(self) -> types.InlineKeyboardMarkup:
        return self.ikm(
            [
                [
                    self.ikb(text=texts.BTN_SUPPORT, url=config.SUPPORT_CHAT),
                    self.ikb(text=texts.BTN_UPDATES, url=config.SUPPORT_CHANNEL),
                ],
                [self.ikb(text=texts.BTN_OWNER, url=self._owner_url())],
            ]
        )

    def ping_markup(self) -> types.InlineKeyboardMarkup:
        return self.ikm(
            [
                [
                    self.ikb(text=texts.BTN_SUPPORT, url=config.SUPPORT_CHAT),
                    self.ikb(text=texts.BTN_UPDATES, url=config.SUPPORT_CHANNEL),
                ]
            ]
        )
