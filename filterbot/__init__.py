import logging
import time
from logging.handlers import RotatingFileHandler

logging.basicConfig(
    format="[%(asctime)s - %(levelname)s] - %(name)s: %(message)s",
    datefmt="%d-%b-%y %H:%M:%S",
    handlers=[
        RotatingFileHandler("log.txt", maxBytes=10485760, backupCount=5),
        logging.StreamHandler(),
    ],
    level=logging.INFO,
)
logging.getLogger("httpx").setLevel(logging.ERROR)
logging.getLogger("pymongo").setLevel(logging.ERROR)
logging.getLogger("pyrogram").setLevel(logging.ERROR)
logger = logging.getLogger(__name__)


__version__ = "1.0.0"

from config import Config

config = Config()
config.check()

boot = time.time()

from filterbot.core.bot import Bot

app = Bot()

from filterbot.core.mongo import MongoDB

db = MongoDB()


async def stop() -> None:
    logger.info("Stopping...")
    try:
        await app.exit()
    except Exception:
        pass
    try:
        await db.close()
    except Exception:
        pass
    logger.info("Stopped.\n")
