# telegram_bot.py

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Replace with your Bot Token
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to the Telegram Bot!\n\n"
        "Available Commands:\n"
        "/start - Welcome message\n"
        "/help - List of commands\n"
        "/echo <message> - Repeat your message"
    )

# /help command
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📖 Available Commands:\n"
        "/start - Welcome message\n"
        "/help - Show this help message\n"
        "/echo <message> - Echo your message"
    )

# /echo command
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.args:
        message = " ".join(context.args)
        await update.message.reply_text(message)
    else:
        await update.message.reply_text("Usage: /echo <message>")

# Main function
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("echo", echo))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
