from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from flask import Flask
import json
import os
import threading

TOKEN = os.getenv("BOT_TOKEN")

with open("contacts.json", "r", encoding="utf-8") as f:
    contacts = json.load(f)

contacts = {k.lower().strip(): v for k, v in contacts.items()}

async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    text = update.message.text.lower().strip()

    if text in contacts:
        await update.message.reply_text(
            f"📞 {contacts[text]}"
        )

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, search)
)

web = Flask(__name__)

@web.route("/")
def home():
    return "Bot ishlayapti"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    web.run(host="0.0.0.0", port=port)

if __name__ == "__main__":
    threading.Thread(target=run_web, daemon=True).start()
    app.run_polling()