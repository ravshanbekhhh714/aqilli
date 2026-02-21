import asyncio
from os import getenv
from dotenv import load_dotenv

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from buttons import savol
load_dotenv()

TOKEN = getenv("BOT_TOKEN")

dp = Dispatcher()


# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Assalomu alaykum {message.from_user.full_name}! Bugungi kayfiyatingizni aniqlasak bo‘ladimi? 😊",reply_markup=savol)


@dp.callback_query()
async def answers(callback:CallbackQuery):
    if callback.data=="ak47":
        await callback.answer()
        await callback.message.answer("Ma shaa Alloh! Shunaqa kayfiyat yuqumli bo‘lsin!")
    elif callback.data=="ak48":
        await callback.answer()
        await callback.message.answer("Demak hali choy ichilmagan ekan ☕")
    elif callback.data=="ak49":
        await callback.answer()
        await callback.message.answer("Xavotir olmang, bot ham siz bilan birga yig‘lamaydi… lekin choy taklif qiladi 😄")

# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
