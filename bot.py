from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = "7824263972:AAHUmn5a1bkCn7BFL9U2-KwXjuKmk1YCZx4"
GROUP_ID = -1001234567890  # Remplace par l'ID de ton groupe

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Bienvenue ! Utilise /menu pour voir les commandes."
    )

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start - Démarrer\n"
        "/menu - Afficher le menu"
    )

async def transfer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id="-1005615249492"
        text=update.message.text
    )
    await update.message.reply_text("✅ Message transféré.")

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("menu", menu))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, transfer))

app.run_polling()