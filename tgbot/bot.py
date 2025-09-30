from telegram import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo, Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Вставь сюда токен от BotFather
BOT_TOKEN = "7264015608:AAEU_j5F0Y7yCezBAychbh-ATQIXG-_Vjn0"
# Публичная ссылка на игру 2048 без пароля
WEBAPP_URL = "https://graceful-griffin-0b0ccf.netlify.app"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton(
                "🎮 Играть в 2048",
                web_app=WebAppInfo(url=WEBAPP_URL)
            )
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Запускай игру:", reply_markup=reply_markup)

def main():
    application = Application.builder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.run_polling()

if __name__ == "__main__":
    main()
