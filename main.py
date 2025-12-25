import math


def task1_variant17():
    """
    Задание 1, вариант 17.
    Даны три действительных числа A, B, C.
    Если они упорядочены по возрастанию или убыванию —
    удвоить их, иначе заменить каждое число на противоположное.
    """
    try:
        a = float(input("Введите A: "))
        b = float(input("Введите B: "))
        c = float(input("Введите C: "))

        if (a < b < c) or (a > b > c):
            a *= 2
            b *= 2
            c *= 2
        else:
            a = -a
            b = -b
            c = -c

        print("Результат:", a, b, c)

    except ValueError:
        print("Ошибка ввода данных")


def task2_variant15():
    """
    Задание 2, вариант 15.
    Подсчитать количество точек, попадающих в область:
    x >= 0, y >= 0 и x^2 + y^2 <= 1
    """
    try:
        n = int(input("Введите количество точек: "))
        count = 0

        for i in range(n):
            x = float(input(f"x{i+1}: "))
            y = float(input(f"y{i+1}: "))

            if x >= 0 and y >= 0 and (x ** 2 + y ** 2 <= 1):
                count += 1

        print("Количество точек в области:", count)

    except ValueError:
        print("Ошибка ввода данных")


def task3_variant17():
    """
    Задание 3, вариант 17.
    Исследование ряда:
    sum (2^n * (n-1)!) / n^n
    """
    try:
        eps = 1e-6
        g = 1e4
        s = 0
        n = 1

        while True:
            term = (2 ** n * math.factorial(n - 1)) / (n ** n)
            s += term

            if abs(term) < eps:
                print("Ряд сходится")
                break

            if abs(term) > g:
                print("Ряд расходится")
                break

            n += 1

        print("Сумма ряда:", s)
        print("Количество итераций:", n)

    except OverflowError:
        print("Переполнение при вычислениях")





from module_tasks import (
    task1_variant17,
    task2_variant15,
    task3_variant17
)


def menu():
    """
    Циклическое меню выполнения заданий
    """
    while True:
        print("\nМЕНЮ")
        print("1 — Задание 1 (вариант 17)")
        print("2 — Задание 2 (вариант 15)")
        print("3 — Задание 3 (вариант 17)")
        print("0 — Выход")

        choice = input("Выберите пункт: ")

        if choice == "1":
            task1_variant17()
        elif choice == "2":
            task2_variant15()
        elif choice == "3":
            task3_variant17()
        elif choice == "0":
            break
        else:
            print("Неверный выбор")


if __name__ == "__main__":
    menu()
