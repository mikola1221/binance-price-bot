import asyncio
import os
import aiohttp
from aiogram.filters import Command
from dotenv import load_dotenv
from aiogram import Dispatcher, Bot
from aiogram.types import Message


load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("BOT_TOKEN не знайдений")

bot = Bot(TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer("Виберіть монету")


async def get_price(symbol: str):
    symbol = symbol.upper() + "USDT"  # додаємо "USDT"
    url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            data = await response.json()
        if "price" not in data:
            return None
        else:   
            return float(data["price"])
        
            
@dp.message()
async def prices(message: Message):
    symbol = message.text 
    if not symbol:
        await message.answer("Будь ласка, введіть назву монети.")
        return
    # символ монети з повідомлення
    price = await get_price(symbol)
    if price is None:
        await message.answer("Монета не знайдена.")
    else:
        if price < 1:
            await message.answer(f"Ціна {symbol.upper()} становить {price:.6f} USDT")
        else:
            await message.answer(f"Ціна {symbol.upper()} становить {price:.2f} USDT")
        

async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
