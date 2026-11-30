from typing import Any

import requests
from loguru import logger

from config_data.config import POISKKINO_API_KEY


HEADERS = {
    "X-API-KEY": POISKKINO_API_KEY or "",
    "Accept": "application/json",
    "User-Agent": "Mozilla/5.0",
}

BASE_URL = "https://api.poiskkino.dev/v1.5/movie"


@logger.catch
def search_movie(
    query: str, limit: int = 3
) -> tuple[list[str], list[str | None], list[dict[str, Any]]]:
    """
    Поиск фильмов по названию через API.
    
    :param query: Поисковой запрос (название фильма).
    :param limit: Максимальное количество возвращаемых результатов.
    :return: Кортеж из списка описаний, списка ссылок на постеры и сырых данных API.
    """
    url = f"{BASE_URL}/search"
    
    params: dict[str, Any] = {
        "query": query,
        "limit": limit,
    }
    
    response = requests.get(url, headers=HEADERS, params=params)
    data = response.json()
    raw_movies_data = data.get("docs", [])
    
    texts = []
    posters = []
    
    for index, movie in enumerate(raw_movies_data[:limit], start=1):
        movie_id = movie.get("id")

        movie_title = movie.get("name") or movie.get("alternativeName") or "Без названия"
        year_val = movie.get("year") or "Неизвестно"
        description = movie.get("description") or movie.get("shortDescription") or "Описание отсутствует."
        
        rating = movie.get("rating") or {}
        rating_kp = rating.get("kp", "-")
        rating_imdb = rating.get("imdb", "-")

        kp_link = f"\nСсылка на Кинопоиск: https://kinopoisk.ru/film/{movie_id}/" if movie_id else ""
        
        text_reply = (
            f"Вариант {index}:\n"
            f"Название: {movie_title}\n"
            f"Год производства: {year_val}\n"
            f"Рейтинг Кинопоиск: {rating_kp}\n"
            f"Рейтинг IMDb: {rating_imdb}\n\n"
            f"Описание:\n{description}"
            f"{kp_link}"
        )
        texts.append(text_reply)
        
        poster = movie.get("poster") or {}
        posters.append(poster.get("url"))
        
    return texts, posters, raw_movies_data


@logger.catch
def get_random_movie() -> tuple[str, str | None]:
    """
    Функция получения случайного фильма
    
    :return: Кортеж из описания фильма и ссылки на постер.
    """
    url = f"{BASE_URL}/random"
    
    response = requests.get(url, headers=HEADERS)
    movie = response.json()

    movie_id = movie.get("id")
    
    movie_title = movie.get("name") or movie.get("alternativeName") or "Без названия"
    year = movie.get("year") or "Неизвестно"
    description = movie.get("description") or movie.get("shortDescription") or "Описание отсутствует."
    
    rating = movie.get("rating") or {}
    rating_kp = rating.get("kp", "-")
    rating_imdb = rating.get("imdb", "-")

    kp_link = f"\nСсылка на Кинопоиск: https://kinopoisk.ru/film/{movie_id}/" if movie_id else ""
    
    text_reply = (
        f"Случайный фильм:\n\n"
        f"{movie_title} ({year})\n\n"
        f"Рейтинг Кинопоиск: {rating_kp}\n"
        f"Рейтинг IMDb: {rating_imdb}\n\n"
        f"Описание:\n{description}"
        f"{kp_link}"
    )
    
    poster = movie.get("poster") or {}
    poster_url = poster.get("url")

    return text_reply, poster_url
