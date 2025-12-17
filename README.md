## Документация по проекту

Для запуска проекта необходимо выполнить следующие действия.

1. Установить зависимости:
```commandline
pip install -r requirements.txt
```

2. Выполнить следующие команды.

- команда для применения миграций для базы данных:

```commandline
python manage.py migrate
```

- команда для запуска приложения:

```commandline
python manage.py runserver
```

- при создании моделей или их изменении необходимо выполнить следующие команды:

```commandline
python manage.py makemigrations
python manage.py migrate
```
