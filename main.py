import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message

# BotFather'dan olgan tokeningizni shu yerga qo'ying
API_TOKEN = '8087216337:AAFtkH9W7y1IKSWsSaXvEevk7kcID-d1juo'

# Loglarni sozlash (xatolarni ko'rish uchun)
logging.basicConfig(level=logging.INFO)

# Bot va Dispatcher yaratamiz
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# --- YANGI QO'SHILGANLARNI O'CHIRISH ---
# F.new_chat_members - kimdir guruhga qo'shilganda yoki qo'shib qo'yilganda ishlaydi
@dp.message(F.new_chat_members)
async def delete_join_message(message: Message):
    try:
        # Xabarni o'chirish
        await message.delete()
        # Konsolga ma'lumot chiqarish (ixtiyoriy)
        print(f"Yangi a'zo xabari o'chirildi: {message.chat.title}")
    except Exception as e:
        print(f"Xatolik: {e}")

# --- GURUHNI TARK ETGANLARNI O'CHIRISH ---
# F.left_chat_member - kimdir guruhdan chiqqanda ishlaydi
@dp.message(F.left_chat_member)
async def delete_leave_message(message: Message):
    try:
        await message.delete()
        print(f"Guruhdan chiqish xabari o'chirildi: {message.chat.title}")
    except Exception as e:
        print(f"Xatolik: {e}")

# --- BOTNI ISHGA TUSHIRISH ---
async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot to'xtatildi.")