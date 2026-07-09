from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

from config import BOT_TOKEN

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "👋 مرحبًا بك في بوت PR GRAM.\n\n"
        "قريبًا سيتم إضافة:\n"
        "🌍 العربية\n"
        "🇺🇸 English\n"
        "🇷🇺 Русский"
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
