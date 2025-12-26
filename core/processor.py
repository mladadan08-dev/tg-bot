from database import repository

from yandex_assistant.assistant import generate_answer


def process_message(platform, platform_id, text):
    user_id = repository.get_or_create_user(platform, platform_id)
    answer = generate_answer(text)
    repository.save_message(user_id, text, answer)
    return answer
