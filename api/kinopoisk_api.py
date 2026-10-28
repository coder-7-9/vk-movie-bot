import requests
from config_data.config import POISKKINO_API_KEY


def search_movie(query):
    """Функция поиска фильма по названию"""
    url = "https://api.poiskkino.dev/v1.5/movie/search"
    
    headers = {
        "X-API-KEY": POISKKINO_API_KEY,
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0"
    }
    
    params = {
        "query": query,
        "limit": 1
    }
    
    try:
        response = requests.get(url, headers=headers, params=params)
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get("docs") and len(data["docs"]) > 0:
                movie = data["docs"][0] 
                
                movie_title = movie.get("name") or movie.get("alternativeName") or "Без названия"
                year = movie.get("year", "Неизвестно")
                
                description = movie.get("description") or movie.get("shortDescription") or "Описание отсутствует."
                
                rating = movie.get("rating", {})
                rating_kp = rating.get("kp") if rating.get("kp") is not None else "-"
                rating_imdb = rating.get("imdb") if rating.get("imdb") is not None else "-"
                
                text_reply = (
                    f"{movie_title} ({year})\n\n"
                    f"Рейтинг Кинопоиск: {rating_kp}\n"
                    f"Рейтинг IMDb: {rating_imdb}\n\n"
                    f"Описание:\n{description}"
                )
                
                poster_url = movie.get("poster", {}).get("url")
                return text_reply, poster_url
            else:
                return "Ничего не найдено по вашему запросу.", None
                
        elif response.status_code == 401:
            return "Ошибка авторизации: проверьте ваш API-ключ в файле .env", None
        else:
            print(f"Ошибка сервера: Код {response.status_code}. Ответ: {response.text[:200]}")
            return f"Произошла ошибка API кино (Код: {response.status_code}).", None
            
    except Exception as e:
        print(f"Непредвиденная ошибка при запросе к API: {e}")
        return "Не удалось выполнить поиск. Попробуйте позже.", None


def advanced_movie_search(title=None, genre=None, year=None, rating=None, limit=3):
    """Функция расширенного поиска по фильтрам"""
    url = "https://api.poiskkino.dev/v1.5/movie"
    
    headers = {
        "X-API-KEY": POISKKINO_API_KEY,
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0"
    }
    
    search_query = title.strip() if (title and title.strip().lower() not in ["все", "всё"]) else ""

    params = {
        "query": search_query,
        "limit": limit
    }
    
    if genre and len(genre.strip()) >= 3 and genre.strip().lower() not in ["все", "всё"]:
        params["genres.name"] = genre.strip().lower()
        
    if year and str(year).strip().lower() != "все":
        params["year"] = year
        
    if rating and str(rating).strip().lower() != "все":
        params["rating.kp"] = rating

    try:
        response = requests.get(url, headers=headers, params=params)
        
        if response.status_code == 200:
            data = response.json()
            raw_movies_data = data.get("docs", [])
            
            if raw_movies_data and len(raw_movies_data) > 0:
                texts = []
                posters = []
                
                for index, movie in enumerate(raw_movies_data[:limit], start=1):
                    movie_title = movie.get("name") or movie.get("alternativeName") or "Без названия"
                    year_val = movie.get("year", "Неизвестно")
                    description = movie.get("description") or movie.get("shortDescription") or "Описание отсутствует."
                    
                    rating_data = movie.get("rating", {})
                    rating_kp = rating_data.get("kp") if rating_data.get("kp") is not None else "-"
                    rating_imdb = rating_data.get("imdb") if rating_data.get("imdb") is not None else "-"
                    
                    text_reply = (
                        f"Вариант {index}:\n"
                        f"Название: {movie_title}\n"
                        f"Год производства: {year_val}\n"
                        f"Рейтинг Кинопоиск: {rating_kp}\n"
                        f"Рейтинг IMDb: {rating_imdb}\n\n"
                        f"Описание:\n{description}"
                    )
                    
                    texts.append(text_reply)
                    
                    poster_url = movie.get("poster", {}).get("url")
                    posters.append(poster_url)
                
                return texts, posters, raw_movies_data
            else:
                return ["Ничего не найдено по вашему запросу."], [None], []
        else:
            print(f"Ошибка расширенного поиска: Код {response.status_code}. Ответ: {response.text[:200]}")
            return ["Не удалось выполнить поиск по фильтрам."], [None], []
            
    except Exception as e:
        print(f"Непредвиденная ошибка в advanced_movie_search: {e}")
        return ["Произошла ошибка при поиске по фильтрам."], [None], []

    
def get_random_movie():
    """Функция получения случайного фильма"""
    url = "https://api.poiskkino.dev/v1.5/movie/random"
    
    headers = {
        "X-API-KEY": POISKKINO_API_KEY,
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0"
    }
    
    try:
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            movie = response.json()
            
            if movie:
                movie_title = movie.get("name") or movie.get("alternativeName") or "Без названия"
                year = movie.get("year", "Неизвестно")
                description = movie.get("description") or movie.get("shortDescription") or "Описание отсутствует."
                
                rating = movie.get("rating", {})
                rating_kp = rating.get("kp") if rating.get("kp") is not None else "-"
                rating_imdb = rating.get("imdb") if rating.get("imdb") is not None else "-"
                
                text_reply = (
                    f"Случайный фильм:\n\n"
                    f"{movie_title} ({year})\n\n"
                    f"Рейтинг Кинопоиск: {rating_kp}\n"
                    f"Рейтинг IMDb: {rating_imdb}\n\n"
                    f"Описание:\n{description}"
                )
                
                poster_url = movie.get("poster", {}).get("url")
                return text_reply, poster_url
            else:
                return "Не удалось получить случайный фильм. База данных пуста.", None
        else:
            print(f"Ошибка сервера при запросе рандома: Код {response.status_code}")
            return "Не удалось получить случайный фильм. Попробуйте позже.", None
            
    except Exception as e:
        print(f"Непредвиденная ошибка в get_random_movie: {e}")
        return "Произошла ошибка при подборе случайного фильма.", None
