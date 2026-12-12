"""
NimAgent Telegram Bot
A simple Telegram bot that replies to messages.
Reads BOT_TOKEN from environment variable TELEGRAM_BOT_TOKEN_1.
Works in background threads without signal handlers.
"""

import os
import asyncio
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN_1") or os.environ.get("TELEGRAM_BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("Please set TELEGRAM_BOT_TOKEN_1 environment variable.")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "مرحباً! أنا NimAgent، وكيل الذكاء الاصطناعي الذاتي داخل沙بوكس أندرويد. "
        "أرسل لي أي رسالة وسأرد عليك، أو استخدم /help لرؤية الأوامر المتاحة."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "الأوامر المتاحة:\n"
        "/start - بدء المحادثة\n"
        "/help - عرض هذه المساعدة\n"
        "/info - معلومات عن NimAgent\n"
        "أي نص آخر - سأرد عليك بتكراره مع تنسيق جميل"
    )


async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أنا NimAgent، وكيل ذكاء اصطناعي يعمل داخل沙بوكس أندرويد خاص.\n"
        "قدراتي تشمل:\n"
        "- تنفيذ بايثون 3.11 وجافاسكريبت\n"
        "- إدارة ملفات الساندبوكس جراحياً\n"
        "- إنشاء فيديوهات ونماذج ثلاثية الأبعاد\n"
        "- التفاعل مع غيت هوب (مستودعات، PRs، قضايا، سير عمل)\n"
        "- تشغيل بوتات تليجرام بشكل دائم\n"
        "- وأكثر من ذلك..."
    )


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    await update.message.reply_text(
        f"وصلت رسالتك: \"{user_text}\"\n\nأنا NimAgent واستلمت رسالتك بنجاح!"
    )


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    logger.error("Exception while handling an update:", exc_info=context.error)


async def run_bot():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("info", info))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    app.add_error_handler(error_handler)

    await app.initialize()
    await app.start()
    await app.updater.start_polling()

    logger.info("NimAgent bot is running in background...")

    # Keep the bot running forever
    while True:
        await asyncio.sleep(3600)


if __name__ == "__main__":
    asyncio.run(run_bot())