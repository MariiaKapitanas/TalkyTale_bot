from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
    CallbackQueryHandler,
    ConversationHandler,
    ContextTypes
)

TOKEN = "8563862076:AAFZgYpvcHONdhzNItUq8qm5rwdpRVERVT0"
GET_COURSE = range(1)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("О STIL", callback_data="about_stil"), 
         InlineKeyboardButton("ВВЕДИТЕ СВОЙ КУРС", callback_data="enter_course")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Привет! Выберите действие:", reply_markup=reply_markup)

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == 'about_stil':
        await query.edit_message_text(text="Вы выбрали раздел \"О STIL\". Здесь будет информация.")
    elif query.data == 'enter_course':
        await query.edit_message_text(text="Введите ваш курс:")
        return GET_COURSE

async def receive_course(update: Update, context: ContextTypes.DEFAULT_TYPE):
    course_value = update.message.text.strip()
    try:
        float(course_value)
        await update.message.reply_text(f"Ваш курс: {course_value}. Здесь будет информация.")
    except ValueError:
        await update.message.reply_text("Ошибка: введите корректное числовое значение!")
        return ConversationHandler.END

def main():
    application = ApplicationBuilder().token(TOKEN).build()

    conv_handler = ConversationHandler(
        entry_points=[
            CommandHandler('start', start),
            CallbackQueryHandler(button_click)
        ],
        states={
            GET_COURSE: [MessageHandler(filters.TEXT & ~filters.COMMAND, receive_course)]
        },
        fallbacks=[]
    )

    application.add_handler(conv_handler)
    print("Бот запущен и слушает обновления...")
    application.run_polling()

if __name__ == '__main__':
    main()