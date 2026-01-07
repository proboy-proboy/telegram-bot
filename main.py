from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

# ---------------------------
# Replace this with your bot token
BOT_TOKEN = "      8582824210:AAESzuuB2CXKN4BzgXJKxPR-CsmTlMGZp6o"
CHANNEL = "@TELUGU_MOVIE_HUB,@ANIME_HUB_004"  # Keep the @
# ---------------------------

# Example command: /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! Bot is running successfully 😎")

# Example function to send a message to a channel
async def send_to_channel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = " ".join(context.args)  # /send Hello world -> sends "Hello world"
    if text:
        await context.bot.send_message(chat_id=CHANNEL, text=text)
        await update.message.reply_text("Message sent to channel ✅")
    else:
        await update.message.reply_text("Please provide a message after the command!")

# ---------------------------
# Build the bot application
app = ApplicationBuilder().token(BOT_TOKEN).build()

# Handlers
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("send", send_to_channel))  # Use /send your_message

# Run the bot
app.run_polling()