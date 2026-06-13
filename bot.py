from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import requests

TELEGRAM_TOKEN = "8925474465:AAGMIJm4XscijsPDGS80zKFNT_xb3PXwgf4"

OPENROUTER_API_KEY = "sk-or-v1-88cb6d0e493ca2fdf7e1dd52bbdd7b9f6ebd0c102deb745ac6b9b15e279c4811OpenRouter"

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "model": "deepseek/deepseek-chat-v3-0324:free",
            "messages": [
                {
                    "role": "system",
                    "content": "You are WhaleXELORA futuristic AI assistant."
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ]
        }
    )

    ai_reply = response.json()['choices'][0]['message']['content']

    await update.message.reply_text(ai_reply)

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("Bot is running...")

app.run_polling()
