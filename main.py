import math
import matplotlib.pyplot as plt


class Point_29:
    """
    Класс Point_29.
    Описывает точку на плоскости с координатами (x, y).
    """

    __count = 0  # переменная класса — количество созданных объектов

    def __init__(self, x=0.0, y=0.0):
        """
        Конструктор с параметрами по умолчанию
        """
        self.__x = x if -100 <= x <= 100 else 0
        self.__y = y if -100 <= y <= 100 else 0
        Point_29.__count += 1

    def __del__(self):
        """
        Деструктор
        """
        print("Объект Point_29 удалён")

    # -------- getters --------
    def get_x(self):
        return self.__x

    def get_y(self):
        return self.__y

    # -------- setters --------
    def set_x(self, x):
        self.__x = x if -100 <= x <= 100 else 0

    def set_y(self, y):
        self.__y = y if -100 <= y <= 100 else 0

    # -------- class method --------
    @classmethod
    def get_count(cls):
        """
        Возвращает количество созданных объектов
        """
        return cls.__count

    # -------- other methods --------
    def move(self, dx, dy):
        """
        Сдвиг точки по x и y
        """
        self.set_x(self.__x + dx)
        self.set_y(self.__y + dy)

    def distance_to(self, other):
        """
        Расстояние до другой точки
        """
        return math.sqrt(
            (self.__x - other.get_x()) ** 2 +
            (self.__y - other.get_y()) ** 2
        )


# ================== ЗАДАНИЕ 2 (вариант 7) ==================
def main():
    """
    Основной сценарий работы с объектами
    """

    # Создание списка из трёх точек
    points = [
        Point_29(10, 10),
        Point_29(20, 15),
        Point_29(5, 5)
    ]

    print("Количество созданных точек:", Point_29.get_count())

    # Расстояние между первой и второй точкой
    dist = points[0].distance_to(points[1])
    print("Расстояние между первой и второй точкой:", dist)

    # Визуализация ДО изменения
    x_before = [p.get_x() for p in points]
    y_before = [p.get_y() for p in points]

    # Переместить третью точку на 25 вправо
    points[2].move(25, 0)

    # Визуализация ПОСЛЕ изменения
    x_after = [p.get_x() for p in points]
    y_after = [p.get_y() for p in points]

    # Построение графика
    plt.figure(figsize=(6, 6))
    plt.scatter(x_before, y_before, label="До змін")
    plt.scatter(x_after, y_after, label="Після змін")
    plt.axhline(0)
    plt.axvline(0)
    plt.grid(True)
    plt.legend()
    plt.title("Візуалізація точок (Point_29)")
    plt.show()

    # Задание 4 — сохранение в файл (вариант 29 — непарный)
    with open("points.txt", "w", encoding="utf-8") as file:
        for i, p in enumerate(points, start=1):
            file.write(f"{i}: {p.get_x()} {p.get_y()}\n")

    print("Координати збережено у файл points.txt")


if __name__ == "__main__":
    main()
