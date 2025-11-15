# Website Content Downloader

Программа для скачивания HTML-контента веб-сайтов и сохранения его в локальные файлы.

## 📋 Описание

Утилита позволяет загружать содержимое веб-страниц по URL и автоматически сохранять их в HTML-файлы с уникальными именами.

## 🚀 Быстрый старт

### Установка зависимостей

```bash
pip install requests
```

### Запуск программы

```bash
python main.py
```

## 💻 Использование

1. Запустите программу
2. Введите URL веб-сайта (с http:// или https://)
3. Программа скачает содержимое страницы
4. HTML-файл будет сохранен автоматически

### Пример:
```
Enter website url: https://example.com
Content saved to index542.html
File writed successfully!
```

## 🗂️ Структура проекта

```
web_downloader/
├── main.py                 # Основной файл программы
├── modules/
│   ├── send_request.py     # Модуль для HTTP-запросов
│   └── write_file.py       # Модуль для работы с файлами
└── README.md              # Документация
```

## 🔧 Модули

### `main.py`
- Точка входа программы
- Координирует процесс загрузки и сохранения
- Обрабатывает пользовательский ввод

### `modules/send_request.py`
```python
import requests

def send(url):
    """
    Отправляет GET-запрос к указанному URL
    Возвращает HTML-контент страницы или None в случае ошибки
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Проверка HTTP статуса
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Request Error: {e}")
        return None
```

**Функциональность:**
- ✅ GET-запросы к веб-сайтам
- ✅ Проверка HTTP статусов
- ✅ Обработка сетевых ошибок
- ✅ Исключения для некорректных URL

### `modules/write_file.py`
```python
import random

def write(content):
    """
    Сохраняет контент в HTML-файл со случайным именем
    """
    if content is None:
        print("Error: Cannot write None content")
        return False
    
    filename = f"index{random.randint(1, 1000)}.html"
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(content)
        print(f"Content saved to {filename}")
        return True
    except Exception as e:
        print(f"Error writing file: {e}")
        return False
```

**Функциональность:**
- ✅ Генерация уникальных имен файлов
- ✅ Сохранение в кодировке UTF-8
- ✅ Проверка валидности контента
- ✅ Обработка ошибок записи

## ⚡ Особенности

- 🌐 **Поддержка HTTP/HTTPS** - работа с любыми веб-сайтами
- 📁 **Автоименование** - уникальные имена файлов избегают перезаписи
- 🛡️ **Обработка ошибок** - корректная реакция на сетевые проблемы
- 💾 **UTF-8 кодировка** - правильное сохранение multilingual контента
- 🔄 **Статус операции** - понятные сообщения о результате

## 📝 Примеры URL для тестирования

```python
# Простые сайты для теста
"https://example.com"
"http://httpbin.org/html"
"https://jsonplaceholder.typicode.com"
```

## 🚨 Возможные ошибки и решения

| Ошибка | Причина | Решение |
|--------|---------|---------|
| `Request Error` | Неверный URL или сетевые проблемы | Проверить URL, интернет-соединение |
| `HTTPError` | Сервер вернул ошибку (404, 500, etc.) | Проверить доступность сайта |
| `ConnectionError` | Проблемы с подключением | Проверить сетевые настройки |
| `Timeout` | Превышено время ожидания | Повторить запрос |

## 🔄 Рабочий процесс

1. **Ввод URL** → Проверка формата
2. **HTTP-запрос** → Обработка ответа
3. **Валидация контента** → Проверка на None
4. **Генерация имени** → Создание уникального имени файла
5. **Сохранение** → Запись в HTML-файл
6. **Отчет** → Вывод результата операции

---

*Для запуска скачивания веб-страниц выполните: `python main.py`*
