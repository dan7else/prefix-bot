import asyncio
import os

from dotenv import load_dotenv
from aiogram import Bot, Dispatcher

from routers import router

load_dotenv("token-bot.env")
TOKEN = os.getenv("TOKEN")



async def main():
    bot = Bot(token=TOKEN)

    dp = Dispatcher()

    dp.include_router(router)


    print("bot started")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())