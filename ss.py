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
    await message.answer("Напиши назву монети, наприклад btc")


async def get_price(symbol: str):
    symbol = symbol.upper() + "USDT"  # додаємо "USDT"
    url = "https://api.binance.com/api/v3/ticker/price"
    timeout = aiohttp.ClientTimeout(total=10) 
    try: 
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url, params={"symbol": symbol}) as response:
                data = await response.json()
                if "price" not in data:
                    return None
                return float(data["price"])
    except (aiohttp.ClientError, asyncio.TimeoutError) as e:
        print(f"Помилка при отриманні ціни для {symbol}: {e}")
    return "network_error"
    

            
@dp.message()
async def prices(message: Message):
    symbol = message.text
 
    if not symbol:
        await message.answer("Будь ласка, введіть назву монети.")
        return
    
    
    symbol = symbol.strip()
    price = await get_price(symbol)
    if price == "network_error":
        await message.answer("Немає з'єднання з Binance. Спробуйте ще раз пізніше.")
    elif price is None:
        await message.answer("Монету не знайдено. Перевірте правильність символу.")
    
    else:
        if price < 1:
            await message.answer(f"Ціна {symbol.upper()} становить {price:.6f} USDT")
        else:
            await message.answer(f"Ціна {symbol.upper()} становить {price:.2f} USDT")
        

async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
