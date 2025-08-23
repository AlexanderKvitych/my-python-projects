import random
import json
import os

# Абсолютний шлях до папки з цим кодом
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# JSON-файл буде саме тут
RESULTS_FILE = os.path.join(BASE_DIR, "results.json")

CHOICES = ['камінь', 'ножиці', 'папір']


def save_results(user_score: int, computer_score: int) -> None:
    """Зберігає рахунок у файл JSON."""
    results = {"user": user_score, "computer": computer_score}
    with open(RESULTS_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=4)


def load_results() -> dict:
    """Завантажує рахунок з файлу або повертає початковий, якщо файл порожній/не існує."""
    try:
        with open(RESULTS_FILE, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                return {"user": 0, "computer": 0}
            return json.loads(content)
    except FileNotFoundError:
        return {"user": 0, "computer": 0}


def get_winner(user: str, computer: str) -> str:
    """Визначає переможця: 'user', 'computer' або 'draw'."""
    if user == computer:
        return 'draw'
    rules = {'камінь': 'ножиці', 'ножиці': 'папір', 'папір': 'камінь'}
    return 'user' if rules[user] == computer else 'computer'


def play_game() -> tuple[int, int]:
    """Одна сесія гри."""
    scores = load_results()
    user_score, computer_score = scores["user"], scores["computer"]

    while True:
        user_choice = input(
            "Виберіть: камінь, ножиці, папір (або 'вийти'): ").lower()
        if user_choice == 'вийти':
            print("Гру завершено!")
            save_results(user_score, computer_score)
            break

        if user_choice not in CHOICES:
            print("Неправильний вибір! Спробуйте ще раз.")
            continue

        computer_choice = random.choice(CHOICES)
        print(f"Комп'ютер вибрав: {computer_choice}")

        winner = get_winner(user_choice, computer_choice)
        if winner == 'draw':
            print("Нічия!")
        elif winner == 'user':
            print("Ви перемогли!")
            user_score += 1
        else:
            print("Комп'ютер переміг!")
            computer_score += 1

        print(f"Рахунок: Ви {user_score}, Комп'ютер {computer_score}")

    return user_score, computer_score


def main() -> None:
    while True:
        play_game()
        play_again = input("Грати ще раз? (так/ні): ").lower()
        if play_again != 'так':
            final_scores = load_results()
            print(
                f"Фінальний рахунок: Ви {final_scores['user']}, Комп'ютер {final_scores['computer']}")
            print("Дякую за гру!")
            break


if __name__ == "__main__":
    main()
