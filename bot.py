import telebot
from telebot.types import Message
import json
import os
import random

TOKEN = "توکن_ربات_خودت_اینجا_بزار"
bot = telebot.TeleBot(TOKEN)

# دیتابیس ساده (json)
if not os.path.exists("data.json"):
    with open("data.json", "w") as f:
        json.dump({}, f)

def load_data():
    with open("data.json", "r") as f:
        return json.load(f)

def save_data(data):
    with open("data.json", "w") as f:
        json.dump(data, f)

# حالت فوروارد (پیشفرض روشن)
forward_enabled = True

# امتیازدهی و لول
@bot.message_handler(func=lambda m: True, content_types=['text'])
def level_system(message: Message):
    global forward_enabled
    data = load_data()
    user_id = str(message.from_user.id)

    if user_id not in data:
        data[user_id] = {"points": 0, "level": 1}

    # هر پیام = +1 امتیاز
    data[user_id]["points"] += 1

    # هر 10 امتیاز = +1 لول
    if data[user_id]["points"] >= data[user_id]["level"] * 10:
        data[user_id]["level"] += 1
        bot.reply_to(message, f"🎉 تبریک {message.from_user.first_name}! لولت رفت روی {data[user_id]['level']}")

    save_data(data)

# دستورات مدیریتی
@bot.message_handler(commands=["forward_on"])
def cmd_forward_on(message: Message):
    global forward_enabled
    if message.chat.type in ["supergroup", "group"]:
        if message.from_user.id in [admin.user.id for admin in bot.get_chat_administrators(message.chat.id)]:
            forward_enabled = True
            bot.reply_to(message, "✅ فوروارد فعال شد")
        else:
            bot.reply_to(message, "⛔ فقط ادمین می‌تونه اینو بزنه")

@bot.message_handler(commands=["forward_off"])
def cmd_forward_off(message: Message):
    global forward_enabled
    if message.chat.type in ["supergroup", "group"]:
        if message.from_user.id in [admin.user.id for admin in bot.get_chat_administrators(message.chat.id)]:
            forward_enabled = False
            bot.reply_to(message, "❌ فوروارد غیرفعال شد")
        else:
            bot.reply_to(message, "⛔ فقط ادمین می‌تونه اینو بزنه")

# فان → جوک ساده
jokes = [
    "😂 دیگه از این خنده‌دارتر نداریم!",
    "یه روز یه ربات بود… باتریش تموم شد 😅",
    "استاد گفت چرا دیر اومدی؟ گفتم وایفای ضعیف بود 😆"
]

@bot.message_handler(commands=["joke"])
def send_joke(message: Message):
    bot.reply_to(message, random.choice(jokes))

# شروع ربات
print("🤖 ربات روشن شد...")
bot.infinity_polling()
