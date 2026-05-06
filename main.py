import telebot
import os

# Берем токен и ID канала из настроек Render (безопасность)
TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID") 

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(content_types=['text', 'photo', 'video', 'voice'])
def handle_message(message):
    try:
        # Пересылаем сообщение в канал
        bot.copy_message(chat_id=CHANNEL_ID, from_chat_id=message.chat.id, message_id=message.message_id)
        bot.reply_to(message, "✅ Твое сообщение отправлено в канал!")
    except Exception as e:
        bot.reply_to(message, "❌ Ошибка при отправке. Проверь, что бот — админ в канале.")

bot.polling(none_stop=True)
