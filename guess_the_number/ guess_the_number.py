
import random


def get_level():

    while True:
        try:
            print("Виберіть рівень складності:")
            print("1 - Легкий (1-100)")
            print("2 - Середній (1-1000)")
            print("3 - Важкий (1-10000)")
            level = int(input("Ваш вибір (1-3): "))

            if level in (1, 2, 3):
                return {1: 100, 2: 1000, 3: 10000}[level]
            print("Будь ласка, виберіть 1, 2 або 3!")
        except ValueError:
            print("Введіть число (1, 2 або 3)!")


def play_game(max_number):

    target = random.randint(1, max_number)
    attempts = 0  # Лічільник спроб

    while True:
        try:
            user_guess = input(
                f"Вгадайте число від 1 до {max_number}, (або 'вийти'): ")

            if user_guess.lower() == 'вийти':
                print("Гру завершено!")
                return False

            user_guess = int(user_guess)
            attempts += 1

            if user_guess < target:
                print('Більше!')
            elif user_guess > target:
                print('Менше!')
            else:
                print(f"Вітаю! Ви вгадали число {target} за {attempts} спроб!")
                return True
        except ValueError:
            print("Введіть число або 'вийти'!")


def main():
    """Основна функція гри."""
    while True:
        max_number = get_level()
        play_game(max_number)
        play_again = input("Грати ще раз? (так/ні): ").lower()
        if play_again != 'так':
            print("Дякую за гру!")
            break


if __name__ == "__main__":
    main()
