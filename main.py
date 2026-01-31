import telebot
import requests
from telebot import types
import json

bot = telebot.TeleBot('8227354486:AAEeO5Tqrnu9LCMcDHQ1a9kT0waJBWJqfcg')
API = '78a719d1745eadc144d5fc345d1ccba4'


@bot.message_handler(commands=['start'])
def start(message):

    bot.send_message(message.chat.id, 'Добро пожаловать! Я смогу подсказать погоду в любом регионе мира! Введи город в котором хочешь узнать погоду:')


@bot.message_handler(content_types=['text'])
def get_weather(message):
    city = message.text.strip().lower()
    res = requests.get(f'http://ru.api.openweathermap.org/data/2.5/weather?q={city}&appid={API}&units=metric')
    data = json.loads(res.text)
    temp = data["main"]["temp"]
    bot.reply_to(message, f'Сейчас погода: {temp}')

    image = 'sunny.png' if temp > 5.0 else 'winter.jpg'
    file = open('./' + image, 'rb')
    bot.send_photo(message.chat.id, file)

    bot.send_message(message.chat.id, 'Вы можете узнать как одеться в данную погоду https://dzen.ru/a/Ziek3JaqBTZ78qMx?ysclid=ml240c2cvu200494189')
bot.polling(none_stop=True)

