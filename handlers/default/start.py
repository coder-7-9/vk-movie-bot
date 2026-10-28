from utils import send_message

def handle_start(user_id):
    """Логика при команде старт/привет"""
    send_message(user_id, "Привет! Я бот для поиска кино. Напиши мне /help, чтобы увидеть список всех команд.")
