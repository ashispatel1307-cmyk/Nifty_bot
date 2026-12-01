import os
import yfinance as yf
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Namaste! Nifty Bot live hai.\n/nifty - Nifty 50 price\n/banknifty - Bank Nifty price")

async def get_price(symbol):
    try:
        data = yf.Ticker(symbol).history(period="1d", interval="1m")
        if data.empty:
            return None
        return round(float(data['Close'].iloc[-1]), 2)
    except:
        return None

async def nifty(update: Update, context: ContextTypes.DEFAULT_TYPE):
    price = await get_price("^NSEI")
    if price:
        await update.message.reply_text(f"Nifty 50: {price}")
    else:
        await update.message.reply_text("Abhi price nahi mil raha, thodi der baad try karo.")

async def banknifty(update: Update, context: ContextTypes.DEFAULT_TYPE):
    price = await get_price("^NSEBANK")
    if price:
        await update.message.reply_text(f"Bank Nifty: {price}")
    else:
        await update.message.reply_text("Abhi price nahi mil raha, thodi der baad try karo.")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("nifty", nifty))
    app.add_handler(CommandHandler("banknifty", banknifty))
    print("Bot started...")
    app.run_polling()

if __name__ == "__main__":
    main()
