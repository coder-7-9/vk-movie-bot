from utils import send_message

def handle_help(user_id):
    """Получение справки о доступных командах бота"""

    send_message(
        user_id, 
        "Я бот для поиска кино.\n\n"
        "Доступные команды:\n"
        "movie_search - поиск фильма по названию.\n"
        "movie_by_rating - подборка фильмов и сериалов по уровню рейтинга.\n"
        "low_budget_movie - поиск кинокартин с низким бюджетом.\n"
        "high_budget_movie - поиск масштабных блокбастеров с высоким бюджетом.\n"
        "history - просмотр вашей истории поисковых запросов.\n"
    )
