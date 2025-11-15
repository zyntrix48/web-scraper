import requests


def send(url):
    try:
        # Исправлено: создаем переменную response через requests.get()
        response = requests.get(url)
        response.raise_for_status()  # Проверяет статус код HTTP
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Request Error: {e}")
        return None
    except Exception as e:
        print(f"Unexpected Error: {e}")
        return None