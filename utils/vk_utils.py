from loader import vk  # Импортируем готовый объект vk из лоадера

def send_message(user_id, text, image_url=None):
    """Функция отправки сообщения пользователю ВК"""
    params = {
        "user_id": user_id,
        "message": text,
        "random_id": 0
    }
    
    if image_url:
        params["attachment"] = image_url
        
    try:
        vk.messages.send(**params)
    except Exception as e:
        print(f"Ошибка отправки сообщения ВК: {e}")
