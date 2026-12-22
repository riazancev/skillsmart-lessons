# Задание 8.

from collections.abc import Callable, Sequence


class Animal:
    def title(self) -> str:
        return "животное"


class Cat(Animal):
    def title(self) -> str:
        return "кот"


class Shelter:
    def adopt(self) -> Animal:
        return Animal()


class CatShelter(Shelter):
    # Ковариантность результата: наследник возвращает кота.

    def adopt(self) -> Cat:
        return Cat()


class ParentList:
    def kind(self) -> str:
        return "универсальный"


class LinkedList(ParentList):
    def kind(self) -> str:
        return "связный"


def titles(animals: Sequence[Animal]) -> list[str]:
    # Ковариантность
    result: list[str] = []
    for animal in animals:
        result.append(animal.title())
    return result


def walk(items: ParentList) -> str:
    return items.kind()


def apply_linked(handler: Callable[[LinkedList], str], items: LinkedList) -> str:
    return handler(items)


def describe_linked(items: LinkedList) -> str:
    # Контравариантность
    handler: Callable[[LinkedList], str] = walk
    return apply_linked(handler, items)
