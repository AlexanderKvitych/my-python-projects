import os
import json
from datetime import datetime

# Абсолютний шлях до папки з цим кодом
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# JSON-файл для збереження історії
HISTORY_FILE = os.path.join(BASE_DIR, 'history.json')


def load_history() -> list:
    """Завантажує історію дій користувача"""
    try:
        with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_action(user_choice: str, text: str, result: dict | int):
    """Зберігає дію користувача в історію"""
    history = load_history()
    history.append({
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "choice": user_choice,
        "text": text,
        "result": result
    })

    with open(HISTORY_FILE, 'w', encoding='utf-8') as f:
        json.dump(history, f, ensure_ascii=False, indent=4)


def count_text(text: str, mode: str = 'both'):
    """Підраховує кількість слів and літер"""
    words = len(text.split())
    letters = sum(1 for c in text if c.isalpha())

    if mode == 'letters':
        return letters
    elif mode == 'words':
        return words
    else:
        return {"words": words, "letters": letters}


def choice():
    SAMPLE_TEXT = "Initial commit with Guess The Number project, README, and .gitignore"
    mode_map = {1: 'letters', 2: 'words', 3: 'both', 4: 'exit'}

    while True:
        try:
            print('\nChoose:')
            print("1 - count the number of letters in your sentence")
            print("2 - count the number of words in your sentence")
            print("3 - count the number of words and letters in a sample sentence")
            print("4 - Exit")

            user_choice = int(input("Your choice (1-4): "))

            if user_choice not in mode_map:
                print("Please choose 1, 2, 3 or 4!")
                continue

            if user_choice == 4:
                print("Exit chosen.")
                return False

            if user_choice == 3:
                result = count_text(SAMPLE_TEXT, mode='both')
                print(
                    f"Words: {result['words']}, Letters: {result['letters']}")
                save_action("sample sentence", SAMPLE_TEXT, result)
                return result

            # Для варіантів 1 і 2 запитуємо рядок
            text = input("Enter your string: ")
            result = count_text(text, mode=mode_map[user_choice])

            if mode_map[user_choice] == 'letters':
                print(f"Letters: {result}")
            elif mode_map[user_choice] == 'words':
                print(f"Words: {result}")

            save_action(mode_map[user_choice], text, result)
            return result

        except ValueError:
            print("Enter a number (1, 2, 3 or 4)!")


def main():
    while True:
        if choice() is False:
            break

        while True:
            repeat = input(
                "Would you like to use it again? (yes/no): ").lower()
            if repeat in ('yes', 'no'):
                break
            print("Enter only 'yes' or 'no'!")

        if repeat != 'yes':
            print("Work completed. Thank you for using it!")
            break


if __name__ == "__main__":
    main()
