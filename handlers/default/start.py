from utils import send_message


def handle_start(user_id: int) -> None:
    """Логика при команде старт/привет

    :param user_id: ID пользователя ВКонтакте.
    """
    send_message(user_id,
                 "Привет! Я бот для поиска кино. "
                 "Напиши мне /help, чтобы увидеть список всех команд."
    )
