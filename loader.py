import vk_api

from config_data.config import VK_TOKEN
from database.models import init_db


# Один раз авторизировались в ВКонтакте и создали переменную vk
vk_session = vk_api.VkApi(token=VK_TOKEN)
vk = vk_session.get_api()

# Инициализируем базу данных Peewee (создаем таблицы при запуске)
init_db()

print("Компоненты бота и база данных Peewee успешно инициализированы.")
