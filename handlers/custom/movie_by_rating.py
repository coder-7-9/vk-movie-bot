from utils import send_message
from api.kinopoisk_api import advanced_movie_search
from database.models import UserState, SearchHistory

def start_movie_by_rating(user_id):
    """Запуск сценария поиска по рейтингу"""
    UserState.delete().where(UserState.user_id == user_id).execute()
    UserState.create(user_id=user_id, command="movie_by_rating", step="waiting_rating")
    send_message(user_id, "Введите минимальный рейтинг фильма (например: 7 или 8.5):")

def handle_rating_steps(user_id, text):
    """Пошаговый сбор данных для поиска по рейтингу"""
    state = UserState.filter(UserState.user_id == user_id).first()
    if not state or state.command != "movie_by_rating":
        return False

    if state.step == "waiting_rating":
        cleaned = text.replace(",", ".")
        try:
            val = float(cleaned)
            if not (0 <= val <= 10):
                raise ValueError
        except ValueError:
            send_message(user_id, "Пожалуйста, введите корректный рейтинг от 0 до 10:")
            return True
            
        state.rating_from = cleaned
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
            send_message(user_id, "Пожалуйста, введите число от 1 до 5:")
            return True

        limit = int(text)
        genre = state.genre
        send_message(user_id, "Выполняю поиск фильмов по рейтингу... Ожидайте.")
        
        texts, posters, raw_movies_data = advanced_movie_search("", genre, limit)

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
