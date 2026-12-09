# Задание 2. Расширение и специализация.


class Point:
    # Родитель. Точка - это круг с нулевым радиусом.

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def radius(self) -> float:
        return 0.0


class Circle(Point):
    # Расширение: наследник задаёт более общий случай родителя.
    # У круга появляется радиус. Нулевой радиус снова даёт точку.

    def __init__(self, x: float, y: float, radius_value: float) -> None:
        super().__init__(x, y)
        self.radius_value = radius_value

    def radius(self) -> float:
        return self.radius_value


class UnitCircle(Circle):
    # Специализация: наследник задаёт более частный случай родителя.
    # Единичный круг — это круг с радиусом 1.

    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, 1.0)


