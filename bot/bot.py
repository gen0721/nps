from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
from config import BOT_TOKEN, WEBAPP_URL

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button = types.KeyboardButton(
        text="Open Marketplace",
        web_app=types.WebAppInfo(url=WEBAPP_URL)
    )
    keyboard.add(button)
    await message.answer("Welcome to Marketplace", reply_markup=keyboard)

# Уведомление о завершении сделки
async def notify_user(user_id: int, text: str):
    try:
        await bot.send_message(user_id, text)
    except:
        pass

executor.start_polling(dp)
