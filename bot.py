import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

from config import BOT_TOKEN, ADMIN_IDS, REPORT_CHANNEL_ID
from handlers import register_all_handlers


async def welcome(message: Message):
    await message.answer("Команды модерации и игры — /help")


def create_dispatcher():
    dp = Dispatcher()
    dp.message.register(welcome, Command("start"))
    register_all_handlers(dp)
    return dp


async def main():
    if not BOT_TOKEN or not ADMIN_IDS or not REPORT_CHANNEL_ID:
        raise SystemExit("Set BOT_TOKEN, ADMIN_IDS and REPORT_CHANNEL_ID in .env")
    async with Bot(token=BOT_TOKEN) as bot:
        await create_dispatcher().start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
