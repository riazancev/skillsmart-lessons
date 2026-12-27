# Задание 9.

import copy
import pickle


class General(object):
    def __new__(cls, *args: object, **kwargs: object) -> "General":
        if cls is General:
            raise TypeError("General is abstract")
        return object.__new__(cls)

    def copy_from(self, source: "General", deep: bool = False) -> None:
        data = copy.deepcopy(source.__dict__) if deep else copy.copy(source.__dict__)
        self.__dict__.clear()
        self.__dict__.update(data)

    def clone(self) -> "General":
        return copy.deepcopy(self)

    def equals(self, other: object, deep: bool = False) -> bool:
        if type(self) is not type(other):
            return False
        if not deep:
            return self.__dict__ == other.__dict__
        if self.__dict__.keys() != other.__dict__.keys():
            return False
        for key, value in self.__dict__.items():
            if not self._deep_equal(value, other.__dict__[key]):
                return False
        return True

    def _deep_equal(self, left: object, right: object) -> bool:
        if isinstance(left, General) or isinstance(right, General):
            if not isinstance(left, General) or not isinstance(right, General):
                return False
            return left.equals(right, True)
        if type(left) is not type(right):
            return False
        if isinstance(left, dict):
            if left.keys() != right.keys():
                return False
            for key, value in left.items():
                if not self._deep_equal(value, right[key]):
                    return False
            return True
        if isinstance(left, (list, tuple)):
            if len(left) != len(right):
                return False
            index = 0
            while index < len(left):
                if not self._deep_equal(left[index], right[index]):
                    return False
                index += 1
            return True
        return left == right

    def serialize(self) -> str:
        return pickle.dumps(self).hex()

    @classmethod
    def deserialize(cls, data: str) -> "General":
        return pickle.loads(bytes.fromhex(data))

    def to_text(self) -> str:
        return f"{type(self).__name__} {self.__dict__}"

    def is_type(self, cls: type) -> bool:
        return isinstance(self, cls)

    def real_type(self) -> type:
        return type(self)


class Any(General):
    pass
