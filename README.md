# Блогикум. Часть 3

Учебный проект на Django: блог с публикациями, категориями,
местоположениями, комментариями и регистрацией пользователей.

## Возможности

- регистрация, вход, выход, смена и восстановление пароля;
- страница профиля `profile/<username>/` и редактирование профиля;
- создание, редактирование и удаление публикаций с изображениями;
- отложенные публикации (дата публикации в будущем);
- комментарии к публикациям с редактированием и удалением;
- пагинация (по 10 публикаций) на главной, в профиле и в категориях;
- пользовательские страницы ошибок 403 (CSRF), 404 и 500;
- «отправка» писем в файловый бэкенд (директория `sent_emails/`).

## Запуск

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cd blogicum
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Необязательно: загрузить фикстуры `python manage.py loaddata ../db.json`.

## Проверка

```bash
pytest          # из корня проекта
flake8          # из корня проекта
```

## Структура

```text
django-sprint4/
├── blogicum/
│   ├── blog/          # публикации, комментарии, профили
│   ├── pages/         # статические страницы и страницы ошибок
│   ├── blogicum/      # настройки и маршруты проекта
│   ├── static/
│   ├── templates/
│   └── manage.py
├── tests/
├── db.json
├── pytest.ini
├── requirements.txt
└── setup.cfg
```
