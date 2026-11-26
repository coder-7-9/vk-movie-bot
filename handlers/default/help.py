from utils import send_message


def handle_help(user_id: int) -> None:
    """Получение справки о доступных командах бота
    
    :param user_id: ID пользователя ВКонтакте.
    """

    send_message(
        user_id,
        "Я бот для поиска кино.\n\n"
        "Доступные команды:\n"
        "movie_search - поиск фильма по названию.\n"
        "random - случайный фильм.\n"
        "history - просмотр вашей истории поисковых запросов.\n"
    )
