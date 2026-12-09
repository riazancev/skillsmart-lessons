import unittest

from task_2 import Circle, Point, UnitCircle


class Task2Tests(unittest.TestCase):
    def test_point_radius_is_zero(self) -> None:
        self.assertEqual(Point(-1.5, -2.0).radius(), 0.0)

    def test_zero_radius_circle(self) -> None:
        self.assertEqual(Circle(3.0, -4.0, 0.0).radius(), 0.0)

    def test_circle_keeps_radius(self) -> None:
        self.assertEqual(Circle(-2.0, 5.0, 3.5).radius(), 3.5)

    def test_unit_circle_radius_is_one(self) -> None:
        self.assertEqual(UnitCircle(-7.0, 0.0).radius(), 1.0)


if __name__ == "__main__":
    unittest.main()
