
import asyncio
import logging

from create_bot import bot, dp
from functions import create_table
import handlers

logging.basicConfig(level=logging.INFO)


async def main():
    await create_table()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())