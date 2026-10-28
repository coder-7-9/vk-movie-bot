import sys
from vk_api.longpoll import VkLongPoll, VkEventType
from loader import vk_session
from utils import set_default_commands, send_message

from handlers import (
    handle_start, handle_help, handle_random,
    start_movie_search, handle_search_steps,
    start_movie_by_rating, handle_rating_steps,
    start_low_budget_movie, handle_low_budget_steps,
    start_high_budget_movie, handle_high_budget_steps,
    start_history_search, handle_history_steps
)

def main():
    set_default_commands(vk_session)
    
    try:
        longpoll = VkLongPoll(vk_session)
        print("Бот успешно запущен и слушает сообщения пользователей...")
    except Exception as e:
        print(f"Критическая ошибка при подключении к LongPoll ВК: {e}")
        sys.exit(1)

    for event in longpoll.listen():
        if event.type == VkEventType.MESSAGE_NEW and event.to_me and event.text:
            user_id = event.user_id
            user_text = event.text.strip()
            user_text_lower = user_text.lower()

            if handle_search_steps(user_id, user_text):
                continue
            elif handle_rating_steps(user_id, user_text):
                continue
            elif handle_low_budget_steps(user_id, user_text):
                continue
            elif handle_high_budget_steps(user_id, user_text):
                continue
            elif handle_history_steps(user_id, user_text):
                continue

            if user_text_lower in ["привет", "старт", "начать", "/start"]:
                handle_start(user_id)
                continue
            elif user_text_lower in ["помощь", "справка", "help", "/help"]:
                handle_help(user_id)
                continue
            elif user_text_lower in ["рандом", "случайный", "random", "/random"]:
                handle_random(user_id)
                continue
            elif user_text_lower == "movie_search":
                start_movie_search(user_id)
                continue
            elif user_text_lower == "movie_by_rating":
                start_movie_by_rating(user_id)
                continue
            elif user_text_lower == "low_budget_movie":
                start_low_budget_movie(user_id)
                continue
            elif user_text_lower == "high_budget_movie":
                start_high_budget_movie(user_id)
                continue
            elif user_text_lower == "history":
                start_history_search(user_id)
                continue

            send_message(
                user_id, 
                "Команда неизвестна. Отправьте /help, чтобы увидеть список доступных команд."
            )

if __name__ == "__main__":
    main()
