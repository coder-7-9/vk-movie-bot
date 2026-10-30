from utils import send_message

def handle_help(user_id):
    """Получение справки о доступных командах бота"""

    send_message(
        user_id, 
        "Я бот для поиска кино.\n\n"
        "Доступные команды:\n"
        "movie_search - поиск фильма по названию.\n"
        "random - случайный фильм.\n"
        "history - просмотр вашей истории поисковых запросов.\n"
    )
