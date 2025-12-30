import telebot
from dotenv import load_dotenv
import os

load_dotenv()
TOKEN = os.getenv('TOKEN')


bot = telebot.TeleBot(TOKEN)

# СНАЧАЛА специфичные команды (порядок важен!)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Я твой первый бот 🤖\nНапиши что-нибудь!")

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(message, 
        "Доступные команды:\n"
        "/start - начать\n"
        "/help - помощь\n"
        "/hello - поздороваться\n"
        "/count - посчитать слова (пример: /count привет мир)")

@bot.message_handler(commands=['hello'])
def hello(message):
    bot.reply_to(message, "здарова заебал")

@bot.message_handler(commands=['count'])
def count_words(message):
    # Получаем текст после команды
    # Например: "/count привет как дела" -> "привет как дела"
    text = message.text.replace('/count', '').strip()
    
    # Если текст пустой
    if not text:
        bot.reply_to(message, "Напиши текст после команды!\nПример: /count привет мир")
        return
    
    # Считаем слова
    words = text.split()  # Разбиваем строку на список слов
    word_count = len(words)  # Считаем количество слов
    
    bot.reply_to(message, f"Слов: {word_count}\nБукв: {len(text)}")

# ПОТОМ общий обработчик (ловит всё остальное)
@bot.message_handler(func=lambda message: True)
def echo(message):
    # Бот просто повторяет твоё сообщение
    bot.reply_to(message, f"Ты написал: {message.text}")

# Запуск бота (он будет работать пока не остановишь)
print("Бот запущен!")
bot.polling()