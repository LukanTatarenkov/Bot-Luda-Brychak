import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart, Command

# Замініть токен на свій
API_TOKEN = "8280730001:AAGxvKJo9J_BrbFQNCHwxoQzTbUz1lHmU-Q"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Обробник команди /start
@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Привіт!😊😘❤️ Я твій Aiogram-бот. Напиши /help або /about.")

# Обробник команди /menu
@dp.message(CommandStart())
async def menu(message: Message):
    await message.answer("Цікавий факт 💡, Мій розклад 📅, Налаштування ⚙️")
# Обробник команди /help
@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer("Ось що я вмію:\n/start - привітання\n/help - довідка\n/about - про мене\n/menu - Цікавий факт 💡, Мій розклад 📅, Налаштування ⚙️")

# Обробник команди /about
@dp.message(Command("about"))
async def about_command(message: Message):
    await message.answer("Я створений на Python з бібліотекою Aiogram! Створений Людкою Бричак!")

# Обробник команди /quiz
@dp.message(Command("quiz"))
async def quiz_command(message: Message):
    await message.answer("Яка мова програмування високого рівня є найстарішою з тих, що використовуються досі?")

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

# Обробка натискань
@dp.message()
async def handle_message(message: Message):
    text = message.text
    if text == "Привіт 👋":
        await message.answer("Привіт-привіт! 👋")
    elif text == "Як справи? 😊":
        await message.answer("Усе чудово! А в тебе?")
    elif text == "Анекдот 🤣":
        await message.answer("Як називається кіт-програміст? — JavaMeow!")
    else:
        await message.answer("Натисни одну з кнопок 😺")

async def main():
    print("Бот запущений...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())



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
