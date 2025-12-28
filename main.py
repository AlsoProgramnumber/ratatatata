import random
import telebot
from telebot import types

token = ""
bot = telebot.TeleBot(token)

stickers = {
    'cherry': 'CAACAgIAAxkBAAIBFWlG146cL4x95c4ZLU4MmRDvJkGXAAIVAAPANk8TzVamO2GeZOc2BA',
    'virus': 'CAACAgIAAxkBAAIBTmlHrZOoPjVIegUSxqZAtu-D0fOnAALrAQACVp29Cs8X25cW0HlCNgQ',
    'bud': 'CAACAgIAAxkBAAIBT2lHrZrR990kMXG-vyUs-XFVzVq6AALjDAACMBPQS6aXpMT1CFhbNgQ',
    'cubigator': 'CAACAgIAAxkBAAIBTWlHrYUW5AABXGilzxdCkQABKq07do8AArMOAAJZ_JlLTTH_Vlaigg42BA',
    'croco': 'CAACAgIAAxkBAAIBUGlHraWAN68rOAGv9gIoyZ8cRGraAAIgCQACGELuCOGKIKihOgrZNgQ',
}

sticker_packs = {
    "CyberpunkNight": "https://t.me/addstickers/CyberpunkNight",
    "APIOpenAIStickers": "https://t.me/addstickers/APIOpenAIStickers",
    "TrustMeImaMarketer": "https://t.me/addstickers/TrustMeImaMarketer"
}


# @bot.message_handler(content_types=['sticker'])
# def sticker(message):
#     msg = bot.send_message(message.chat.id, "Як назвати стікер?")
#     stickers['temp'] = message.sticker.file_id
#     bot.register_next_step_handler(msg, set_sticker_name)


# def set_sticker_name(message):
#     stickers[message.text] = stickers['temp']
#     del stickers['temp']
#     bot.send_message(message.chat.id, "Стікер збережено")


# @bot.message_handler(commands=['random_sticker'])
# def random_sticker(message):
#     keys_list = list(stickers.keys())
#     random_number = random.randint(0, len(keys_list) - 1)
#     random_key = keys_list[random_number]
#     random_sticker = stickers[random_key]
#     bot.send_message(message.chat.id, "Тримай стікер!")
#     bot.send_sticker(message.chat.id, random_sticker)


# @bot.message_handler(commands=['random_sticker_pack'])
# def random_sticker(message):
#     keys_list = list(sticker_packs.keys())
#     random_number = random.randint(0, len(keys_list) - 1)
#     random_key = keys_list[random_number]
#     random_sticker_pack = sticker_packs[random_key]
#     bot.send_message(message.chat.id, "Тримай пак стікерів!")
#     bot.send_message(message.chat.id, random_sticker_pack)


@bot.message_handler(commands=['start'])
def start(message):
    keyboard = types.ReplyKeyboardMarkup(one_time_keyboard=True)
    keyboard.row("Додати стікер", "Додати стікер пак")
    keyboard.row("Рандомний стікер", "Рандомний стікер пак")
    keyboard.row("Стікер в емоджі", "Емоджі в стікер")
    msg = bot.send_message(
        message.chat.id, "Оберіть дію:", reply_markup=keyboard)
    bot.register_next_step_handler(msg, select_action)


def select_action(message):
    if message.text == "Додати стікер":
        get_sticker(message)
    elif message.text == "Додати стікер пак":
        get_sticker_pack(message)
    elif message.text == "Рандомний стікер":
        random_sticker(message)
    elif message.text == "Рандомний стікер пак":
        random_sticker_pack(message)
    elif message.text == "Стікер в емоджі":
        msg = bot.send_message(message.chat.id, "Надішли мені стрікер:")
        bot.register_next_step_handler(msg, sticker_to_emoji)
    elif message.text == "Емоджі в стікер":
        msg = bot.send_message(message.chat.id, "Надішли мені емоджі:")
        bot.register_next_step_handler(msg, emoji_to_sticker)
    else:
        bot.send_message(
            message.chat.id, "Вибач, я тебе не зрозумів. Давай спочатку.")
        start(message)


# Додати стікер
def get_sticker(message):
    msg = bot.send_message(
        message.chat.id, "Надішли стікер, який ти хочеш зберегти")
    bot.register_next_step_handler(msg, save_sticker)


def save_sticker(message):
    stickers['temp'] = message.sticker.file_id
    msg = bot.send_message(message.chat.id, "Як назвати стікер?")
    bot.register_next_step_handler(msg, set_sticker_name)


def set_sticker_name(message):
    stickers[message.text] = stickers['temp']
    del stickers['temp']
    bot.send_message(message.chat.id, "Стікер збережено")
    start(message)

# Додати стікер пак
def get_sticker_pack(message):
    msg =bot.send_message(message.chat.id, "Надішли посилання на стікер пак, який ти хочеш зберегти?")
    bot.register_next_step_handler(msg, save_sticker_pack)


def save_sticker_pack(message):
    sticker_pack_link = message.text
    if not sticker_pack_link.startswith("https://"):
        bot.send_message(message.chat.id, "Надіслано не правильне посилання")
        start(message)
        return
    sticker_packs['temp'] = sticker_pack_link
    msg = bot.send_message(message.chat.id, "Як назвати стікер пак?")
    bot.register_next_step_handler(msg, save_sticker_pack_name)


def save_sticker_pack_name(message):
    sticker_packs[message.text] = sticker_packs['temp']
    del sticker_packs['temp']
    bot.send_message(message.chat.id, "Стікер збережено")
    start(message)


# Рандомний стікер
def random_sticker(message):
    keys_list = list(stickers.keys())
    random_number = random.randint(0, len(keys_list) - 1)
    random_key = keys_list[random_number]
    random_sticker = stickers[random_key]
    bot.send_message(message.chat.id, "Тримай стікер!")
    bot.send_sticker(message.chat.id, random_sticker)
    start(message)


# Рандомний стікер пак
def random_sticker_pack(message):
    keys_list = list(sticker_packs.keys())
    random_number = random.randint(0, len(keys_list) - 1)
    random_key = keys_list[random_number]
    random_sticker_pack = sticker_packs[random_key]
    bot.send_message(message.chat.id, "Тримай пак стікерів!")
    bot.send_message(message.chat.id, random_sticker_pack)
    start(message)


def sticker_to_emoji(message):
    if message.content_type == "sticker":
        emoji = message.sticker.emoji
        if emoji:
            bot.send_message(message.chat.id, f"Емоджі цього стікера: {emoji}")
        else:
            bot.send_message(
                message.chat.id, "Цей стікер не має закріпленого емоджі.")
    else:
        bot.send_message(message.chat.id, "Це не стікер! Спробуй ще раз.")
    start(message)


def emoji_to_sticker(message):
    if message.content_type == "text":
        user_emoji = message.text.strip()
        found = False
        try:
            sticker_set = bot.get_sticker_set("HotCherry")
            for sticker in sticker_set.stickers:
                if sticker.emoji == user_emoji:
                    bot.send_sticker(message.chat.id, sticker.file_id)
                    found = True
                    break
            if not found:
                bot.send_message(
                    message.chat.id, f"На жаль, у даному наборі не знайдено стікера для: {user_emoji}")
        except:
            bot.send_message(message.chat.id, "Помилка при пошуку стікерів.")
    else:
        bot.send_message(message.chat.id, "Це не емоджі! Спробуй ще раз.")
    start(message)


if __name__ == '__main__':
    print('Бот запущений...')
    bot.polling(non_stop=True)