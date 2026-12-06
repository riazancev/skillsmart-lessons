# Task 1. Inheritance, composition, polymorphism.


class Engine:

    def __init__(self, power_hp: int) -> None:
        self.power_hp = power_hp

    def thrust(self) -> str:
        return f"{self.power_hp} л.с."


class Vehicle:
    # ancestor: an engine and a move() command.

    def __init__(self, engine: Engine) -> None:
        self.engine = engine  # composition: a vehicle has an engine

    def move(self) -> str:
        return f"транспорт движется ({self.engine.thrust()})"


class Car(Vehicle):
    # is-a: a car is a vehicle, extends the ancestor and overrides move().

    def __init__(self, engine: Engine, seats: int) -> None:
        super().__init__(engine)
        self.seats = seats

    def move(self) -> str:
        return f"легковой едет, мест {self.seats} ({self.engine.thrust()})"


class Truck(Vehicle):
    # is-a: another refinement - payload and its own move().

    def __init__(self, engine: Engine, payload_kg: int) -> None:
        super().__init__(engine)
        self.payload_kg = payload_kg

    def move(self) -> str:
        return f"грузовик везёт {self.payload_kg} кг ({self.engine.thrust()})"


def route(vehicle: Vehicle) -> str:
    # polymorphism: declared as Vehicle, the object is a Car or a Truck.
    return vehicle.move()


def main() -> None:
    # One ancestor variable points at different descendants in turn.
    vehicle: Vehicle = Car(Engine(150), seats=4)
    print(route(vehicle))

    vehicle = Truck(Engine(400), payload_kg=8000)
    print(route(vehicle))


if __name__ == "__main__":
    main()

