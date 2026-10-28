import datetime
from utils import send_message
from database.models import UserState, SearchHistory

def start_history_search(user_id):
    """Запуск сценария просмотра истории запросов"""
    UserState.delete().where(UserState.user_id == user_id).execute()
    UserState.create(user_id=user_id, command="history", step="waiting_date")
    send_message(user_id, "За какую дату вы хотите посмотреть историю? Введите в формате ДД.ММ.ГГГГ (например, 25.10.2026):")

def handle_history_steps(user_id, text):
    """Обработка ввода даты и вывод истории нумерованным списком"""
    state = UserState.filter(UserState.user_id == user_id).first()
    if not state or state.command != "history":
        return False

    if state.step == "waiting_date":
        try:
            search_date = datetime.datetime.strptime(text.strip(), "%d.%m.%Y").date()
        except ValueError:
            send_message(user_id, "Неверный формат даты. Пожалуйста, введите дату как ДД.ММ.ГГГГ:")
            return True

        history_records = SearchHistory.select().where(
            (SearchHistory.user_id == user_id) & 
            (SearchHistory.search_date >= datetime.datetime.combine(search_date, datetime.time.min)) &
            (SearchHistory.search_date <= datetime.datetime.combine(search_date, datetime.time.max))
        ).order_by(SearchHistory.search_date.asc())

        if not history_records.exists():
            send_message(user_id, f"За дату {text} история поисковых запросов пуста.")
            state.delete_instance()
            return True

        lines = [f"История поиска за {text}:"]
        
        for index, record in enumerate(history_records, start=1):
            lines.append(f"{index} - {record.title}")
            
        output_text = "\n\n".join(lines)
        
        send_message(user_id, output_text)
        state.delete_instance()
        return True

    return False
