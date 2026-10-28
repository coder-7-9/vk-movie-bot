from utils import send_message
from api.kinopoisk_api import advanced_movie_search
from database.models import UserState, SearchHistory

def start_high_budget_movie(user_id):
    """Запуск сценария поиска высокобюджетных фильмов"""
    UserState.delete().where(UserState.user_id == user_id).execute()
    UserState.create(user_id=user_id, command="high_budget_movie", step="waiting_name")
    
    send_message(user_id, "Введите ключевое слово для поиска (или напишите 'все'):")

def handle_high_budget_steps(user_id, text):
    """Пошаговый сбор данных для высокобюджетных фильмов через Peewee ORM"""
    state = UserState.filter(UserState.user_id == user_id).first()
    if not state or state.command != "high_budget_movie":
        return False

    if state.step == "waiting_name":
        state.title = "" if text.lower() == "все" else text
        state.step = "waiting_genre"
        state.save()
        send_message(user_id, "Введите желаемый жанр фильма или напишите 'все':")
        return True

    elif state.step == "waiting_genre":
        state.genre = text
        state.step = "waiting_limit"
        state.save()
        send_message(user_id, "Какое количество вариантов вам вывести? Введите число от 1 до 5:")
        return True

    elif state.step == "waiting_limit":
        if not text.isdigit() or not (1 <= int(text) <= 5):
            send_message(user_id, "Пожалуйста, введите количество вариантов от 1 до 5:")
            return True

        limit = int(text)
        title = state.title
        genre = state.genre

        send_message(user_id, "Ищу фильмы с высоким бюджетом... Ожидайте.")
        
        texts, posters, raw_movies_data = advanced_movie_search(title, genre, limit)

        for i in range(len(texts)):
            poster_url = posters[i] if i < len(posters) else None
            send_message(user_id, texts[i], poster_url)

            if i < len(raw_movies_data):
                movie = raw_movies_data[i]
                SearchHistory.create(
                    user_id=user_id,
                    title=movie.get("title"),
                    description=movie.get("description"),
                    rating=movie.get("rating"),
                    year=movie.get("year"),
                    genre=movie.get("genre"),
                    age_rating=movie.get("age_rating"),
                    poster_url=movie.get("poster_url")
                )

        state.delete_instance()
        return True

    return False
