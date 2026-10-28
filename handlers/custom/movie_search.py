from utils import send_message
from api.kinopoisk_api import advanced_movie_search
from database.models import UserState, SearchHistory, PaginationCache

def start_movie_search(user_id):
    """Запуск сценария поиска фильма"""
    UserState.delete().where(UserState.user_id == user_id).execute()
    UserState.create(user_id=user_id, command="movie_search", step="waiting_name")
    send_message(user_id, "Введите название фильма или сериала, который вы хотите найти:")

def handle_search_steps(user_id, text):
    """Пошаговый сбор данных и управление пагинацией"""
    state = UserState.filter(UserState.user_id == user_id).first()
    
    if text.lower() in ["вперед", "следующий", "next"]:
        show_cached_page(user_id, direction=1)
        return True
    if text.lower() in ["назад", "предыдущий", "back"]:
        show_cached_page(user_id, direction=-1)
        return True

    if not state or state.command != "movie_search":
        return False

    if state.step == "waiting_name":
        state.title = text
        state.step = "waiting_genre"
        state.save()
        send_message(user_id, "Введите желаемый жанр фильма или напишите 'все':")
        return True
        
    elif state.step == "waiting_genre":
        genre = text
        title = state.title
        
        send_message(user_id, "Выполняю поиск (лимит: 3 варианта)... Ожидайте.")
        
        texts, posters, raw_movies_data = advanced_movie_search(title, genre, limit=3)
        
        if not raw_movies_data:
            send_message(user_id, "По вашему запросу ничего не найдено.")
            state.delete_instance()
            return True
            
        for movie in raw_movies_data:
            current_count = SearchHistory.select().where(SearchHistory.user_id == user_id).count()
            
            # Если записей 10 или больше, удаляем самую старую (первую по дате)
            if current_count >= 10:
                oldest_record = SearchHistory.select().where(SearchHistory.user_id == user_id).order_by(SearchHistory.search_date.asc()).first()
                if oldest_record:
                    oldest_record.delete_instance()

            rating_data = movie.get("rating", {})
            kp_rating = rating_data.get("kp") if isinstance(rating_data, dict) else rating_data

            poster_data = movie.get("poster", {})
            p_url = poster_data.get("url") if isinstance(poster_data, dict) else movie.get("poster_url")

            SearchHistory.create(
                user_id=user_id,
                title=movie.get("name") or movie.get("alternativeName") or "Без названия",
                description=movie.get("description") or movie.get("shortDescription") or "Описание отсутствует.",
                rating=str(kp_rating) if kp_rating is not None else "-",
                year=movie.get("year"),
                genre=genre,
                age_rating=movie.get("ageRating"),
                poster_url=p_url
            )
            
        PaginationCache.delete().where(PaginationCache.user_id == user_id).execute()
        
        cache = PaginationCache.create(
            user_id=user_id,
            current_index=0,
            movie_1_text=texts[0] if len(texts) > 0 else None,
            movie_1_poster=posters[0] if len(posters) > 0 else None,
            movie_2_text=texts[1] if len(texts) > 1 else None,
            movie_2_poster=posters[1] if len(posters) > 1 else None,
            movie_3_text=texts[2] if len(texts) > 2 else None,
            movie_3_poster=posters[2] if len(posters) > 2 else None
        )
        
        send_message(user_id, f"Найдено вариантов: {len(raw_movies_data)}. Вывожу первый:")
        send_message(user_id, cache.movie_1_text, cache.movie_1_poster)
        send_message(user_id, "Используйте команды 'вперед' и 'назад' для навигации по результатам поиска.")
        
        state.delete_instance()  # Закрываем стейт ввода, управление переходит к навигации
        return True

    return False

def show_cached_page(user_id, direction):
    """Функция переключения страниц пагинации"""
    cache = PaginationCache.filter(PaginationCache.user_id == user_id).first()
    if not cache:
        return
        
    new_index = cache.current_index + direction
    
    pages = []
    if cache.movie_1_text: pages.append((cache.movie_1_text, cache.movie_1_poster))
    if cache.movie_2_text: pages.append((cache.movie_2_text, cache.movie_2_poster))
    if cache.movie_3_text: pages.append((cache.movie_3_text, cache.movie_3_poster))
    
    if 0 <= new_index < len(pages):
        cache.current_index = new_index
        cache.save()
        
        text, poster = pages[new_index]
        send_message(user_id, f"Вариант {new_index + 1} из {len(pages)}:")
        send_message(user_id, text, poster)
    else:
        send_message(user_id, "Дальше вариантов нет.")
