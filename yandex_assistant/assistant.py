from database import repository
from yandex_assistant.llm import ask_yandex_gpt


def generate_answer(question):
    knowledge = repository.get_knowledge()
    context = "\n".join(knowledge)

    # ограничиваем, чтобы запрос не ломался
    context = context[:12000]

    return ask_yandex_gpt(question, context)
