from typing import final


class General:
    @final
    def real_type(self) -> type:
        return type(self)

    @final
    def clone(self) -> "General":
        return type(self)()


class Any(General):
    def label(self) -> str:
        return "any"


class Item(Any):
    def label(self) -> str:
        return "item"
