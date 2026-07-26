import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

# Настройка логирования (чтобы видеть ошибки в консоли)
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", 
    level=logging.INFO
)

# Укажите ваш токен от BotFather
TOKEN = "8908136431:AAE3_tQqSZSflL3gs4-rLgR_maFdI36kods"

# Обработчик команды /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Создаем кнопку (текст кнопки и данные, которые она отправляет)
    keyboard = [
        [InlineKeyboardButton("Нажми меня! 🚀", callback_data="button_clicked", style="danger")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    # Отправляем сообщение с кнопкой
    await update.message.reply_text(
        "Привет! Нажми на кнопку ниже:", 
        reply_markup=reply_markup
    )

def main():
    # Создаем объект приложения
    app = Application.builder().token(TOKEN).build()

    # Регистрируем команду /start
    app.add_handler(CommandHandler("start", start))

    print("🤖 Бот запущен и готов к работе...")
    # Запускаем бота
    app.run_polling()

if __name__ == "__main__":
    main()
  
