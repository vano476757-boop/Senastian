import telebot
import os
from flask import Flask
from threading import Thread

# Настройка бота
TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")
bot = telebot.TeleBot(TOKEN)

# Настройка микро-сервера для Render
app = Flask('')

@app.route('/')
def home():
    return "Бот запущен!"

def run():
    app.run(host='0.0.0.0', port=8080)

# Основная логика бота
@bot.message_handler(content_types=['text', 'photo', 'video', 'voice'])
def handle_message(message):
    try:
        bot.copy_message(chat_id=CHANNEL_ID, from_chat_id=message.chat.id, message_id=message.message_id)
        bot.reply_to(message, "✅ Отправлено!")
    except Exception as e:
        print(f"Ошибка: {e}")

# Запуск сервера в отдельном потоке
def keep_alive():
    t = Thread(target=run)
    t.start()

if __name__ == "__main__":
    keep_alive()
    bot.polling(none_stop=True)
