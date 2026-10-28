from utils import send_message
from api import get_random_movie

def handle_random(user_id):
    """Логика при команде рандом"""
    send_message(user_id, "Выбираю случайный фильм... Ожидайте.")
    reply_text, poster = get_random_movie()
    send_message(user_id, reply_text, poster)
