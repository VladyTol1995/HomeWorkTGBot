import telebot
import dotenv
import os

dotenv.load_dotenv()
token = os.getenv("my_token")#токен из файла .env

bot = telebot.TeleBot(token)
user = "Vlad"

@bot.message_handler(commands = ['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Приветствую!")

@bot.message_handler(content_types=["text"])
def echo(message):
    if user in message.text:
        bot.send_message(message.chat.id, "Ба! Знакомые все лица!")
    else:
        bot.send_message(message.chat.id, message.text)





bot.polling(none_stop=True)