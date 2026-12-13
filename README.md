# Binance Price Bot

A Telegram bot that shows the live price of any cryptocurrency from the Binance API.

## Features
- Send a coin name (for example `btc`, `ETH`, `doge`) and get its current price in USDT
- Works with any letter case
- Rounds the price: 6 decimals if it is below 1, otherwise 2
- Replies "coin not found" for unknown coins instead of crashing
- Does not crash on stickers, photos or other non-text messages

## Tech stack
- Python 3
- aiogram 3 (Telegram Bot API, async)
- aiohttp (HTTP requests to Binance)
- python-dotenv (keeps the bot token out of the code)

## How to run
1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Create a `.env` file in the project folder:
   ```
   BOT_TOKEN=your_telegram_bot_token
   ```
3. Start the bot:
   ```
   python3 ss.py
   ```
4. Open the bot in Telegram and send `/start`.

## Example
```
User: btc
Bot:  Ціна BTC становить 62101.50 USDT
```



