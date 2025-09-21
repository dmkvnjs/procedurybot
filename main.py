import telebot
import json


from telebot import types
import datetime

TOKEN = "7040768937:AAFlVMz7I_0R4mocAd7W5zz8_7rvqGS2EEw"
data = {}
new_data = []
bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def handle_start(message):
    bot.send_message(message.chat.id, "Бот для записи на процедуры запущен.")


def add_appointment(date, time, client):
    try:
        with open("data.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        data["appointments"].append(new_data)
        with open("data.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
    except FileNotFoundError:
        print("Файла не существует")


def add_review(client, text):
    try:
        with open("data.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        data["review"].append(new_data)
        with open("data.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
    except FileNotFoundError:
        print("Файла не существует")


# @bot.message_handler(commands=["show_dates"])
# def handle_show_dates(message):
#     bot.send_message(message.chat.id, text=f"Выбирите дату:", reply_markup=generate_keyboard())
#
#
# @bot.callback_query_handler(func=lambda call: True)
# def show_dates(call):
#     if "word" in call.data:
#         data = call.data.replace("word:", "")
#         bot.send_message(call.message.chat.id, text=f"Вы выбрали {data}")
#     elif "word2" in call.data:
#         ...
#
#
# def generate_keyboard():
#     keyboard = types.InlineKeyboardMarkup()
#     for i in range(1, 7):
#         data = f"Дата: {datetime.date.today()}"
#         button = types.InlineKeyboardButton(text=data, callback_data=data)
#         keyboard.add(button)
#
#     return keyboard


@bot.message_handler(commands=["make_an_appointment"])
def handle_make_an_appointment(message):
    bot.send_message(
        message.chat.id, text="Выбирите дату:", reply_markup=generate_keyboard())


@bot.callback_query_handler(func=lambda call: True)
def make_an_appointment(call):
    if "word" in call.data:
        data = call.data.replace("word:", "")
        bot.send_message(call.message.chat.id, text=f"Вы выбрали {data}")
        bot.register_next_step_handler_by_chat_id(handle_select_time)
    elif "word2" in call.data:
        ...

def generate_keyboard():
    keyboard = types.InlineKeyboardMarkup()
    for i in range(1, 7):
        data = f"Дата: {datetime.date.today()}"
        button = types.InlineKeyboardButton(text=data, callback_data=data)
        keyboard.add(button)

    return keyboard



def handle_select_time(message):
    bot.send_message(
        message.chat.id, text="Выбирите время:", reply_markup=generate_keyboard2()
    )


@bot.callback_query_handler(func=lambda call: True)
def select_time(call):
    if "word" in call.data2:
        data2 = call.data2.replace("word:", "")
        bot.send_message(
            call.message.chat.id, text=f"Вы записаны на {data} в {data2}. Ждём вас!"
        )


def generate_keyboard2():
    keyboard2 = types.InlineKeyboardMarkup()
    for i in range(1, 3):
        data2 = f"Время: {datetime.time(hour=0, minute=0, second=0)}"
        button = types.InlineKeyboardButton(text=data2, callback_data=data2)
        keyboard2.add(button)

    return keyboard2

@bot.message_handler(commands=["add_review"])
def handle_review(message):
    bot.send_message(message.chat.id, text="Напишите отзыв ")

# @bot.register_next_step_handler_by_chat_id()
#     add_review(message, message.text)


if __name__ == "__main__":
    bot.infinity_polling()
