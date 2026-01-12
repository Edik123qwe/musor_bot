import telebot
import random
# Замени 'TOKEN' на токен твоего бота
# Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot('token')
facts = ['нельзя мусорить','Переход на чистые источники энергии', 'Очистка выбросов', 'Экологичный транспорт']
plast = ['одежда', 'обувь', 'мебель', 'строй материалы', 'техника']
@bot.message_handler(commands=['graz'])
def send_welcome(message):
    bot.reply_to(message, f'факты: {random.choice (facts)}!')

@bot.message_handler(commands=['plastik'])
def send_plastir(message):
    bot.reply_to(message, f'из пластика можно сделать: {random.choice (plast)}!')


@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, f'Привет! Я бот {bot.get_me().first_name}!')


@bot.message_handler(commands=['hello'])
def send_hello(message):
    name = message.from_user.first_name
    bot.reply_to(message, f"Привет, {name}! Как дела?")


@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)


bot.polling()