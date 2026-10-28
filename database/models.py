from datetime import datetime
from peewee import SqliteDatabase, Model, IntegerField, CharField, BooleanField, DateTimeField, TextField

# Указываем файл базы данных
db = SqliteDatabase('bot_database.db')

class BaseModel(Model):
    """Базовая модель, которая связывает все остальные таблицы с нашей БД"""
    class Meta:
        database = db

class UserState(BaseModel):
    """Таблица для хранения опроса пользователя"""
    user_id = IntegerField(primary_key=True)
    command = CharField()
    step = CharField()
    title = CharField(null=True)
    genre = CharField(null=True)
    limit = IntegerField(null=True)
    rating_from = CharField(null=True)

class SearchHistory(BaseModel):
    """Таблица для хранения истории"""
    user_id = IntegerField()
    search_date = DateTimeField(default=datetime.now)
    title = CharField(null=True)
    description = TextField(null=True)
    rating = CharField(null=True)
    year = CharField(null=True)
    genre = CharField(null=True)
    age_rating = CharField(null=True)
    poster_url = CharField(null=True)
    is_watched = BooleanField(default=False)

class PaginationCache(BaseModel):
    """Таблица для кэширования результатов поиска и отслеживания текущей страницы пагинации"""
    user_id = IntegerField()
    current_index = IntegerField(default=0)
    movie_1_text = TextField(null=True)
    movie_1_poster = CharField(null=True)
    movie_2_text = TextField(null=True)
    movie_2_poster = CharField(null=True)
    movie_3_text = TextField(null=True)
    movie_3_poster = CharField(null=True)

def init_db():
    """Создание таблиц при старте бота"""
    db.connect()
    # Добавляем все три таблицы для автоматического создания
    db.create_tables([UserState, SearchHistory, PaginationCache], safe=True)
    db.close()
