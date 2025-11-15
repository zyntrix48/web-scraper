import random


def write(content):
    if content is None:
        print("Error: Cannot write None content")
        return False
    
    filename = f"index{random.randint(1, 1000)}.html"  # Добавлено расширение .html
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(content)
        print(f"Content saved to {filename}")
        return True
    except Exception as e:
        print(f"Error writing file: {e}")
        return False