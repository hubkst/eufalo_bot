import asyncio
from aiogram import Bot, Dispatcher, types
from config import BOT_TOKEN
from keyboards import main_menu

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    @dp.message_handler(commands=["start"])
    async def start(message: types.Message):
        await message.answer(
            "Olá! 🇵🇹\nЯ бот для изучения португальских глаголов.\n\nВыбери раздел:",
            reply_markup=main_menu
        )

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
