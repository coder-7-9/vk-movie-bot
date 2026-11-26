from typing import Any

# Готовый объект API ВКонтакте, инициализированный в loader.py
from loader import vk  


def send_message(user_id: int, text: str, image_url: str | None = None) -> None:
    """
    Отправка сообщения пользователю ВКонтакте.

    :param user_id: ID пользователя ВКонтакте.
    :param text: Текст сообщения.
    :param image_url: Ссылка или вложение изображения (опционально).
    """
    params: dict[str, Any] = {
        "user_id": user_id,
        "message": text,
        "random_id": 0,
    }

    if image_url:
        params["attachment"] = image_url

    try:
        vk.messages.send(**params)
    except Exception as e:
        print(f"Ошибка отправки сообщения ВК: {e}")
