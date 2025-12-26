from core.processor import process_message


def handle_telegram_message(user_id, text):
    return process_message(
        platform="telegram",
        platform_id=user_id,
        text=text
    )
