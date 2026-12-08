# Lab 5: Web Parser с базой данных

## Описание
Парсер комментариев с форумов с сохранением в SQLite базу данных. Использует requests и BeautifulSoup4 для парсинга HTML.

## Структура проекта
```
Lab_5/
├── src/
│   ├── database.py      # DatabaseRepository для работы с SQLite
│   └── parser.py        # ForumParser для парсинга веб-страниц
├── tests/
│   ├── test_database.py # Тесты для DatabaseRepository (20 тестов)
│   └── test_parser.py   # Тесты для ForumParser (12 тестов)
├── requirements.txt     # Зависимости проекта
└── README.md           # Документация
```

## Установка
```bash
pip install -r requirements.txt
```

## Использование

### DatabaseRepository
```python
from src.database import DatabaseRepository

repo = DatabaseRepository('comments.db')

# Добавление комментария
comment_id = repo.add("John", "Hello world!")

# Получение по ID
comment = repo.get_by_id(comment_id)

# Получение по имени автора
comments = repo.get_by_name("John")

# Обновление
repo.update(comment_id, "John Updated", "Updated message")

# Удаление
repo.delete(comment_id)

repo.close()
```

### ForumParser
```python
from src.parser import ForumParser
from src.database import DatabaseRepository

parser = ForumParser()
repo = DatabaseRepository('comments.db')

# Парсинг страницы
comments = parser.parse_page("https://example.com/forum")

# Сохранение в БД
saved_count = parser.save_to_db(comments, repo)

repo.close()
```

## Запуск тестов
```bash
# Все тесты
python -m unittest discover -s tests

# Только тесты БД
python -m unittest tests.test_database -v

# Только тесты парсера
python -m unittest tests.test_parser -v
```

## Формат данных

### Таблица comments
- **id** (INTEGER PRIMARY KEY AUTOINCREMENT) - уникальный идентификатор
- **name** (TEXT NOT NULL) - имя автора (до 256 символов)
- **message** (TEXT NOT NULL) - текст комментария (до 8096 символов)

### Формат HTML для парсинга
```html
<div class="comment">
    <span class="author">Имя автора</span>
    <div class="message">Текст комментария</div>
</div>
```

## Валидация
- Имя автора: не пустое, до 256 символов
- Сообщение: не пустое, до 8096 символов
- ID комментария: положительное целое число

## Требования
- Python 3.7+
- requests 2.31.0
- beautifulsoup4 4.12.2
- lxml 4.9.3
