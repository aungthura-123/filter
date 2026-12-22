import asyncio
import importlib
import signal
from contextlib import suppress

from filterbot import app, db, logger, stop
from filterbot.plugins import all_modules


async def idle():
    loop = asyncio.get_running_loop()
    stop_event = asyncio.Event()

    for sig in (signal.SIGINT, signal.SIGTERM, signal.SIGABRT):
        with suppress(NotImplementedError):
            loop.add_signal_handler(sig, stop_event.set)
    await stop_event.wait()


async def main():
    await db.connect()
    await app.boot()
    try:
        sudoers = await db.get_sudoers()
        app.sudoers.update(sudoers)
        logger.info(f"Loaded {len(app.sudoers)} sudo users.")

        for module in all_modules:
            importlib.import_module(f"filterbot.plugins.{module}")
        logger.info(f"Loaded {len(all_modules)} modules.")

        await idle()
    finally:
        await stop()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
