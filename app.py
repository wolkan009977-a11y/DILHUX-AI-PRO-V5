import os
import asyncio
from threading import Thread

from flask import Flask

from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from config import BOT_TOKEN
from ai import chat
from database import add_user

# ==========================
# START
# ==========================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    add_user(
        user.id,
        user.first_name,
        user.username,
    )

    await update.message.reply_text(
        "🌹 DILHUX AI PRO V5 غا خۇش كەلدىڭىز!\n\n"
        "🤖 OpenAI GPT-5.5 بىلەن ئىشلەيدۇ.\n"
        "💬 خالىغان تىلدا سۆزلەڭ."
    )


# ==========================
# CHAT
# ==========================

async def ai_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    user = update.effective_user

    await context.bot.send_chat_action(
        chat_id=update.effective_chat.id,
        action=ChatAction.TYPING,
    )

    answer = await chat(user.id, text)

    await update.message.reply_text(answer)


# ==========================
# FLASK
# ==========================

web_app = Flask(__name__)

@web_app.route("/")
def home():
    return "DILHUX AI PRO V5 Running!"


def run_web():
    port = int(os.environ.get("PORT", 10000))
    web_app.run(
        host="0.0.0.0",
        port=port,
        debug=False,
        use_reloader=False,
    )


# ==========================
# MAIN
# ==========================

def main():

    # Python 3.14 ئۈچۈن Event Loop
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    application = (
        Application.builder()
        .token(BOT_TOKEN)
        .build()
    )

    application.add_handler(
        CommandHandler("start", start)
    )

    application.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            ai_message,
        )
    )

    Thread(
        target=run_web,
        daemon=True,
    ).start()

    print("🚀 DILHUX AI PRO V5 Started...")

    application.run_polling(
        drop_pending_updates=True,
        close_loop=False,
    )


if __name__ == "__main__":
    main()
