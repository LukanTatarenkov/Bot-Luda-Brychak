import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart, Command

# Замініть токен на свій
API_TOKEN = "8280730001:AAGxvKJo9J_BrbFQNCHwxoQzTbUz1lHmU-Q"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Обробка текстових повідомлень
@dp.message()
async def reply_to_message(message: Message):
    text = message.text.lower()

    if "привіт" in text:
        await message.answer("Привіт, Людка!")
    elif "як справи" in text:
        await message.answer("У мене все добре! А в тебе?")
    elif "що ти вмієш" in text:
        await message.answer("Я можу відповідати на команди та повідомлення!")
    elif "анекдот" in text or "жарт" in text:
        await message.answer("Як називається комп’ютерна миша без хвоста? — Бездротова!")
    elif "мені сумно" in text:
        await message.answer("Не сумуй! Все буде добре 😊")
    else:
        await message.answer("Я ще не знаю, як відповісти на це... 🤔")


# Обробник команди /start
@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Привіт!😊😘❤️ Я твій Aiogram-бот. Напиши /help або /about.")

# Обробник команди /help
@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer("Ось що я вмію:\n/start - привітання\n/help - довідка\n/about - про мене\n/menu - Цікавий факт 💡, Мій розклад 📅, Налаштування ⚙️")

# Обробник команди /about
@dp.message(Command("about"))
async def about_command(message: Message):
    await message.answer("Я створений на Python з бібліотекою Aiogram! Створений Людкою Бричак!")

async def main():
    print("Бот запущений...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

# Запуск
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

# Запуск
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
