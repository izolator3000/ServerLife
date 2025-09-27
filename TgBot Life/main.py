from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
    CallbackQueryHandler,
    ContextTypes
)  
from os import remove 
from ya_disk_manager import YaDiskManager
from config import TELEGRAM_BOT_TOKEN, YA_DRIVE_TOKEN, ClientID, ClientSecret, FILE_DIARY_NAME, TEMPORARY_FILE
from utils import LOGGER


class TelegramHandler:
    def __init__(self):
        self.ya_disk = YaDiskManager(ClientID, ClientSecret, YA_DRIVE_TOKEN)

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        keyboard = [[KeyboardButton("/newentry")]]
        reply_markup = ReplyKeyboardMarkup(keyboard)
        await update.message.reply_text("Добро пожаловать в ваш дневник.", reply_markup=reply_markup)

    async def handle_new_entry(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text("Отправьте ваше сообщение для записи в дневнике.")
        return "WAITING_FOR_ENTRY"

    async def save_diary_entry(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_message = f"{update.effective_user.first_name}: {update.message.text}\n"
        try:

            self.ya_disk.download(FILE_DIARY_NAME, TEMPORARY_FILE)
            open(TEMPORARY_FILE, 'a', encoding='Windows-1251').write(user_message)
            self.ya_disk.remove(FILE_DIARY_NAME, True)
            self.ya_disk.upload(TEMPORARY_FILE, FILE_DIARY_NAME)
            await update.message.reply_text("Сообщение успешно сохранено в дневнике.")
            remove(TEMPORARY_FILE)

        except Exception as err:
            LOGGER.error(f"Ошибка при сохранении на Яндекс Диск: {err}")
            await update.message.reply_text("Возникла проблема при сохранении записи.")

    async def error_handler(self, update: object, context: ContextTypes.DEFAULT_TYPE):
        LOGGER.error(msg=f"Update {update} caused error {context.error}")

def main():
    handler = TelegramHandler()
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

    # Обработчики команд
    app.add_handler(CommandHandler("start", handler.start))
    app.add_handler(CommandHandler("newentry", handler.handle_new_entry))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handler.save_diary_entry))

    # Обработчик ошибок
    app.add_error_handler(handler.error_handler)

    # Запуск бота
    app.run_polling()

if __name__ == '__main__':
    main()