import unittest

from task_1 import Car, Engine, Truck, Vehicle, route


class Task1Tests(unittest.TestCase):
    def test_engine_zero_power(self) -> None:
        self.assertIn("0", Engine(0).thrust())

    def test_vehicle_uses_its_engine(self) -> None:
        self.assertIn("транспорт", Vehicle(Engine(90)).move())

    def test_car_overrides_move(self) -> None:
        self.assertIn("легковой", Car(Engine(150), seats=0).move())

    def test_route_picks_truck(self) -> None:
        truck = Truck(Engine(400), payload_kg=0)
        self.assertIsInstance(truck, Vehicle)
        self.assertIn("грузовик", route(truck))


if __name__ == "__main__":
    unittest.main()

