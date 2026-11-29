from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

TOKEN = "7824263972:AAHUmn5a1bkCn7BFL9U2-KwXjuKmk1YCZx4"
GROUP_ID = -1001234567890

async def transfer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=GROUP_ID,
        text=update.message.text
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, transfer))
app.run_polling()