from api import get_random_movie
from utils import send_message


def handle_random(user_id: int) -> None:
    """Логика при команде рандом

    :param user_id: ID пользователя ВКонтакте.
    """
    send_message(user_id, "Выбираю случайный фильм... Ожидайте.")
    reply_text, poster = get_random_movie()
    send_message(user_id, reply_text, poster)
