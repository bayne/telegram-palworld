import telegram
import time
import subprocess
import json
from dataclasses import dataclass
import asyncio
from argparse import ArgumentParser
from aiogram import Bot
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from typing import Literal
# --- Configuration ---
CONF_PATH = "conf.json"

@dataclass
class Conf:
    LOG_FILE_PATH: str
    TELEGRAM_BOT_TOKEN: str
    TELEGRAM_CHAT_ID: str

conf_ = json.load(open(CONF_PATH, 'r'))

LOG_FILE_PATH = conf_['LOG_FILE_PATH']
TELEGRAM_BOT_TOKEN = conf_['TELEGRAM_BOT_TOKEN']
TELEGRAM_CHAT_ID = conf_['TELEGRAM_CHAT_ID']
# --- End Configuration ---

async def main() -> None:
    token = TELEGRAM_BOT_TOKEN
    chat_id = TELEGRAM_CHAT_ID

    async with Bot(
        token=token,
        default=DefaultBotProperties(
            parse_mode=ParseMode.HTML,
        ),
    ) as bot:
        print(f"Tailing log file: {LOG_FILE_PATH}")
        p = subprocess.Popen(
            [
                'tail', '-n0', '-f', LOG_FILE_PATH
            ],
            stdout=subprocess.PIPE
        )
        while True:
            line = p.stdout.readline()
            if line:
                await bot.send_message(chat_id=chat_id, text=line)


if __name__ == "__main__":
    asyncio.run(main())
