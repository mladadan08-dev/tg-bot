import requests

from config import YANDEX_API_KEY, YANDEX_FOLDER_ID


def speech_to_text(audio_bytes: bytes) -> str:
    url = "https://stt.api.cloud.yandex.net/speech/v1/stt:recognize"

    headers = {
        "Authorization": f"Api-Key {YANDEX_API_KEY}"
    }

    params = {
        "folderId": YANDEX_FOLDER_ID,
        "lang": "ru-RU"
    }

    response = requests.post(
        url,
        headers=headers,
        params=params,
        data=audio_bytes,
        timeout=30
    )

    data = response.json()

    if "result" not in data:
        return ""

    return data["result"]
