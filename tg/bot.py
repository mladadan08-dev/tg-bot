import requests
import telebot

from config import BOT_TOKEN
from tg.handler import handle_telegram_message
from yandex_assistant.speech import speech_to_text

bot = telebot.TeleBot(BOT_TOKEN)


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "Здравствуйте. Я помощник по API Bitrix24."
    )


@bot.message_handler(content_types=["text"])
def handle_text(message):
    user_id = str(message.from_user.id)
    text = message.text

    response = handle_telegram_message(user_id, text)

    bot.send_message(message.chat.id, response)


@bot.message_handler(content_types=["voice"])
def handle_voice(message):
    try:
        file_info = bot.get_file(message.voice.file_id)
        file_url = f"https://api.telegram.org/file/bot{BOT_TOKEN}/{file_info.file_path}"

        audio_bytes = requests.get(file_url).content

        text = speech_to_text(audio_bytes)

        if not text:
            bot.send_message(message.chat.id, "Не удалось распознать голосовое сообщение.")
            return

        response = handle_telegram_message(
            message.from_user.id,
            text
        )

        bot.send_message(
            message.chat.id,
            f"текст:\n{text}\n\nОтвет:\n{response}"
        )

    except Exception as e:
        bot.send_message(
            message.chat.id,
            "Ошибка гс."
        )


def run_bot():
    print("ttt")
    bot.infinity_polling(timeout=10, long_polling_timeout=5, allowed_updates=[])


if __name__ == "__main__":
    run_bot()
