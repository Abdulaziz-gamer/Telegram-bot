from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder, CommandHandler, ContextTypes,
    MessageHandler, filters, CallbackQueryHandler
)

# /start buyrug‘i handleri
async def start(update: Update):
    user = update.effective_user
    await update.message.reply_text(
        f"Salom, {user.first_name}! Men sizning Telegram botingizman.\n"
        "Quyidagi buyruqlardan foydalanishingiz mumkin:\n"
        "/help - yordam\n"
        "/echo - men siz yozgan matnni takrorlayman\n"
        "/buttons - tugmalar bilan o‘yin"
    )

# /help buyrug‘i handleri
async def help_command(update: Update):
    await update.message.reply_text(
        "/start - Botni ishga tushurish\n"
        "/help - Yordam olish\n"
        "/echo <matn> - Siz yozgan matnni takrorlash\n"
        "/buttons - Inline tugmalar bilan ishlash"
    )

# /echo buyrug‘i handleri — foydalanuvchining matnini takrorlaydi
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = ' '.join(context.args)
    if not text:
        await update.message.reply_text("Iltimos, matn kiriting. Misol: /echo Salom!")
    else:
        await update.message.reply_text(text)

# /buttons buyrug‘i — inline tugmalar chiqaradi
async def buttons(update: Update):
    keyboard = [
        [
            InlineKeyboardButton("Tugma 1", callback_data='1'),
            InlineKeyboardButton("Tugma 2", callback_data='2'),
        ],
        [InlineKeyboardButton("Tugma 3", callback_data='3')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text('Tugmalardan birini tanlang:', reply_markup=reply_markup)

# Tugma bosilganda ishlovchi funksiya
async def button_handler(update: Update):
    query = update.callback_query
    await query.answer()
    data = query.data
    await query.edit_message_text(text=f"Siz tugma {data} ni tanladingiz!")

# Matnli xabarlarni umumiy qabul qiluvchi (bu yerda faqat salomga javob beradi)
async def handle_message(update: Update):
    text = update.message.text.lower()
    if "salom" in text:
        await update.message.reply_text("Salom! Qanday yordam berishim mumkin?")
    else:
        await update.message.reply_text("Kechirasiz, men buni tushunmadim. /help deb yozing.")

# Asosiy funksiya — botni ishga tushirish uchun
async def main():
    # Tokeningizni shu yerga yozing
    TOKEN = ""

    application = ApplicationBuilder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("echo", echo))
    application.add_handler(CommandHandler("buttons", buttons))
    application.add_handler(CallbackQueryHandler(button_handler))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Bot ishga tushdi...")
    await application.run_polling()

import asyncio
if __name__ == "__main__":
    asyncio.run(main())
