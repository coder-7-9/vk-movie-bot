def set_default_commands() -> None:
    """
    Утилита для инициализации списка команд бота.
    Вызывается один раз при запуске main.py.
    """
    commands_list: list[tuple[str, str]] = [
        ("start", "Запустить бота"),
        ("help", "Вывести справку по всем командам"),
        ("movie_search", "Найти фильм или сериал по названию"),
        ("random", "Выбрать рандомный фильм"),
        ("history", "Просмотреть историю ваших поисковых запросов")
    ]
    
    print("Список зарегистрированных команд для бота:")
    for cmd, description in commands_list:
        print(f"  /{cmd} - {description}")
