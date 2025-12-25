import numpy as np
import math


# =========================
# ЗАВДАННЯ 1 (Варіант 29)
# =========================

def deg_to_rad(D):
    """
    Переводить кут з градусів у радіани.
    D — дійсне число, 0 ≤ D ≤ 360
    """
    if not (0 <= D <= 360):
        raise ValueError("Кут повинен бути в межах [0, 360]")
    return D * math.pi / 180


def process_angles(angle_list):
    """
    Приймає список кутів у градусах,
    повертає список кутів у радіанах
    """
    return [deg_to_rad(d) for d in angle_list]


def task1_runner():
    """
    Ввід, обчислення та вивід результатів (без параметрів)
    """
    try:
        n = int(input("Скільки кутів ввести? "))
        angles = []
        for i in range(n):
            d = float(input(f"Кут {i + 1}: "))
            angles.append(d)

        result = process_angles(angles)

        print("\nРезультат (радіани):")
        for r in result:
            print(r)

    except Exception as e:
        print("Помилка:", e)


# =========================
# ЗАВДАННЯ 2 (Варіант 7)
# =========================

def matrix_processing(filename):
    """
    Внутрішня функція.
    Зчитує матрицю з файлу.
    Повертає:
    - список (min, max) для кожного рядка
    - відсортовану матрицю
    """
    matrix = np.loadtxt(filename)
    if matrix.ndim != 2:
        raise ValueError("Файл повинен містити двовимірну матрицю")

    row_stats = []
    diffs = []

    for row in matrix:
        mn = np.min(row)
        mx = np.max(row)
        row_stats.append((mn, mx))
        diffs.append(mx - mn)

    # сортування рядків за зростанням (max - min)
    sorted_indices = np.argsort(diffs)
    sorted_matrix = matrix[sorted_indices]

    return row_stats, sorted_matrix


def task2_runner():
    """
    Зовнішня функція (без параметрів)
    """
    try:
        filename = input("Введіть ім'я файлу з матрицею: ")

        stats, sorted_matrix = matrix_processing(filename)

        print("\nМінімум і максимум у кожному рядку:")
        for i, (mn, mx) in enumerate(stats):
            print(f"Рядок {i + 1}: min = {mn}, max = {mx}")

        print("\nВідсортована матриця:")
        print(sorted_matrix)

    except Exception as e:
        print("Помилка:", e)




from functions import task1_runner, task2_runner

def main():
    while True:
        print("\nОберіть завдання:")
        print("1 — Завдання 1 (DegToRad)")
        print("2 — Завдання 2 (Матриця)")
        print("0 — Вихід")

        choice = input("Ваш вибір: ")

        if choice == "1":
            task1_runner()
        elif choice == "2":
            task2_runner()
        elif choice == "0":
            print("Завершення роботи.")
            break
        else:
            print("Невірний вибір!")


if __name__ == "__main__":
    main()
