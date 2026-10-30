from loguru import logger

import requests
from config_data.config import POISKKINO_API_KEY


HEADERS = {
        "X-API-KEY": POISKKINO_API_KEY,
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0"
    }

BASE_URL = "https://api.poiskkino.dev/v1.5/movie"


@logger.catch
def search_movie(query, limit=3):
    """Функция поиска фильма по названию"""
    url = f"{BASE_URL}/search"
    
    params = {
        "query": query,
        "limit": 3
    }
    
    response = requests.get(url, headers=HEADERS, params=params)
    data = response.json()
    raw_movies_data = data.get("docs", [])
    
    texts = []
    posters = []
    
    for index, movie in enumerate(raw_movies_data[:limit], start=1):
        movie_title = movie.get("name") or movie.get("alternativeName") or "Без названия"
        year_val = movie.get("year") or "Неизвестно"
        description = movie.get("description") or movie.get("shortDescription") or "Описание отсутствует."
        
        rating = movie.get("rating") or {}
        rating_kp = rating.get("kp", "-")
        rating_imdb = rating.get("imdb", "-")
        
        text_reply = (
            f"Вариант {index}:\n"
            f"Название: {movie_title}\n"
            f"Год производства: {year_val}\n"
            f"Рейтинг Кинопоиск: {rating_kp}\n"
            f"Рейтинг IMDb: {rating_imdb}\n\n"
            f"Описание:\n{description}"
        )
        texts.append(text_reply)
        
        poster = movie.get("poster") or {}
        posters.append(poster.get("url"))
        
    return texts, posters, raw_movies_data


@logger.catch
def get_random_movie():
    """Функция получения случайного фильма"""
    url = f"{BASE_URL}/random"
    
    response = requests.get(url, headers=HEADERS)
    movie = response.json()
    
    movie_title = movie.get("name") or movie.get("alternativeName") or "Без названия"
    year = movie.get("year") or "Неизвестно"
    description = movie.get("description") or movie.get("shortDescription") or "Описание отсутствует."
    
    rating = movie.get("rating") or {}
    rating_kp = rating.get("kp", "-")
    rating_imdb = rating.get("imdb", "-")
    
    text_reply = (
        f"Случайный фильм:\n\n"
        f"{movie_title} ({year})\n\n"
        f"Рейтинг Кинопоиск: {rating_kp}\n"
        f"Рейтинг IMDb: {rating_imdb}\n\n"
        f"Описание:\n{description}"
    )
    
    poster = movie.get("poster") or {}
    poster_url = poster.get("url")

    return text_reply, poster_url
