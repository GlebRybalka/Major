import math


def integer10():
    """
    Integer10.
    Дано тризначне додатне число.
    Вивести спочатку його останню цифру (одиниці),
    а потім — середню цифру (десятки).
    """
    try:
        n = int(input("Введіть тризначне додатне число: "))
        if n < 100 or n > 999:
            raise ValueError("Число не є тризначним додатним")

        units = n % 10
        tens = (n // 10) % 10

        print("Остання цифра (одиниці):", units)
        print("Середня цифра (десятки):", tens)

    except ValueError as e:
        print("Помилка:", e)


def real_expression_38():
    """
    Завдання 38.
    Обчислити значення виразу:

        y = (3*cos^2(x)*sin^2(x + 27°) + (1/3)*log_4^2(|x + 0.7|))
            ----------------------------------------------------
                          2*e^(x^2 + 0.5)

    """
    try:
        x = float(input("Введіть значення x: "))

        # Переведення градусів у радіани
        x_rad = math.radians(x)
        x_plus_27_rad = math.radians(x + 27)

        # Перевірка області визначення логарифма
        if abs(x + 0.7) <= 0:
            raise ValueError("Логарифм не визначений")

        numerator = (
            3 * (math.cos(x_rad) ** 2) * (math.sin(x_plus_27_rad) ** 2)
            + (1 / 3) * (math.log(abs(x + 0.7), 4) ** 2)
        )

        denominator = 2 * math.exp(x ** 2 + 0.5)

        y = numerator / denominator

        print("Значення y =", y)

    except ValueError as e:
        print("Помилка:", e)


def boolean18():
    """
    Boolean18.
    Перевірити істинність висловлювання:
    «Серед трьох даних цілих чисел є хоча б одна пара співпадаючих».
    """
    try:
        a = int(input("Введіть перше ціле число: "))
        b = int(input("Введіть друге ціле число: "))
        c = int(input("Введіть третє ціле число: "))

        result = (a == b) or (a == c) or (b == c)

        print("Результат:", result)

    except ValueError:
        print("Помилка: введено неціле число")


def main():
    """
    Головна функція запуску програми
    """
    print("Оберіть завдання:")
    print("1 — Integer10")
    print("2 — Математичний вираз (№38)")
    print("3 — Boolean18")

    choice = input("Ваш вибір: ")

    if choice == "1":
        integer10()
    elif choice == "2":
        real_expression_38()
    elif choice == "3":
        boolean18()
    else:
        print("Невірний вибір")


if __name__ == "__main__":
    main()
