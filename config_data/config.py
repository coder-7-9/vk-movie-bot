import os

from dotenv import find_dotenv, load_dotenv


if not find_dotenv():
    exit("Переменные окружения не загружены, т.к отсутствует файл .env")
else:
    load_dotenv()

VK_TOKEN = os.getenv("VK_TOKEN")
POISKKINO_API_KEY = os.getenv("POISKKINO_API_KEY")

raw_group_id = os.getenv("GROUP_ID")
GROUP_ID = int(raw_group_id) if raw_group_id and raw_group_id.isdigit() else None

if not VK_TOKEN or not POISKKINO_API_KEY:
    raise ValueError("Ошибка: Проверьте, что VK_TOKEN и POISKKINO_API_KEY есть в файле .env")

DEFAULT_COMMANDS = (
    ("start", "Запустить бота"),
    ("help", "Вывести доступные команды")
)
