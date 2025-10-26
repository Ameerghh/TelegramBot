import os
import telebot

# قراءة التوكن ومعرف القناة من متغيرات البيئة
TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")

if not TOKEN or not CHANNEL_ID:
    raise SystemExit("Missing BOT_TOKEN or CHANNEL_ID environment variables")

bot = telebot.TeleBot(TOKEN, parse_mode=None)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "أرسل لي الملف هنا ✅")

@bot.message_handler(content_types=['document', 'photo', 'video'])
def handle_file(message):
    try:
        if message.content_type == 'document':
            bot.send_document(CHANNEL_ID, message.document.file_id)
        elif message.content_type == 'photo':
            bot.send_photo(CHANNEL_ID, message.photo[-1].file_id)
        elif message.content_type == 'video':
            bot.send_video(CHANNEL_ID, message.video.file_id)

        bot.send_message(message.chat.id, "تم استلام الملف وإرساله للقناة ✅")
    except:
        pass

if __name__ == "__main__":
    bot.infinity_polling()