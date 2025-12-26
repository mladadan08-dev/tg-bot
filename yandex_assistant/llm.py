import requests

from config import YANDEX_API_KEY, YANDEX_FOLDER_ID

YANDEX_GPT_URL = "https://llm.api.cloud.yandex.net/foundationModels/v1/completion"


def ask_yandex_gpt(question: str, context: str = "") -> str:
    headers = {
        "Authorization": f"Api-Key {YANDEX_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "modelUri": f"gpt://{YANDEX_FOLDER_ID}/yandexgpt/latest",
        "completionOptions": {
            "stream": False,
            "temperature": 0.2,
            "maxTokens": 500
        },
        "messages": [
            {
                "role": "system",
                "text": "Ты помощник по документации API Bitrix24. Отвечай кратко и точно."
            },
            {
                "role": "user",
                "text": f"{context}\n\nВопрос: {question}"
            }
        ]
    }

    response = requests.post(
        YANDEX_GPT_URL,
        headers=headers,
        json=payload,
        timeout=30
    )

    data = response.json()

    return data["result"]["alternatives"][0]["message"]["text"]
