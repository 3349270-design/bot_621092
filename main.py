import os, asyncio
from aiogram import Bot, Dispatcher, types, filters
from aiogram.contrib.fsm_storage.memory import MemoryStorage

TOKEN = os.getenv("BOT_TOKEN")
bot = Bot(token=TOKEN)
storage = MemoryStorage()
dp = Dispatcher(bot, storage=storage)

@dp.message(filters.Command("start"))
async def start(message: types.Message):
    await message.answer("Привет! Я бот-погода.")

@dp.message(filters.Text(startswith="\/weather"))
async def weather(message: types.Message):
    city = message.text.split(" ")[1]
    await message.answer(f"В {city} +15, ясно.")

@dp.message_handler(content_types=types.ContentTypes.ALL)
async def default(message: types.Message):
    await message.answer("Используй /weather Город.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())