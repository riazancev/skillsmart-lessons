from enum import IntEnum


class BloomFilter:

    class Unite(IntEnum):
        NIL = 0
        OK = 1
        ERR = 2

    class Intersect(IntEnum):
        NIL = 0
        OK = 1
        ERR = 2

    ## Ctor

    # post: empty filter; bit_len() == max(bit_len, 1); hash_count() == max(hash_count, 1); statuses are NIL
    def __init__(self, bit_len: int, hash_count: int) -> None:
        if bit_len < 1:
            bit_len = 1
        if hash_count < 1:
            hash_count = 1
        self._bit_len = bit_len
        self._hash_count = hash_count
        self.clear()

    ## Commands

    # post: might_contain(value) is true; every value accepted before the call stays accepted
    def add(self, value: str) -> None:
        for index in range(self._hash_count):
            self._set_bit(self._hash(value, index))

    # pre: other.bit_len() == bit_len() and other.hash_count() == hash_count()
    # post: OK, and a bit is set exactly when it was set in either filter; ERR leaves the filter unchanged
    def unite(self, other: "BloomFilter") -> None:
        if not self._compatible(other):
            self._unite_status = BloomFilter.Unite.ERR
            return
        self._bits |= other._bits
        self._unite_status = BloomFilter.Unite.OK

    # pre: other.bit_len() == bit_len() and other.hash_count() == hash_count()
    # post: OK, and self accepts a value exactly when both filters accepted it before the call; ERR leaves the filter unchanged
    def intersect(self, other: "BloomFilter") -> None:
        if not self._compatible(other):
            self._intersect_status = BloomFilter.Intersect.ERR
            return
        self._bits &= other._bits
        self._intersect_status = BloomFilter.Intersect.OK

    # post: no value is accepted; bit_len() and hash_count() stay the same; statuses are NIL
    def clear(self) -> None:
        self._bits = 0
        self._unite_status = BloomFilter.Unite.NIL
        self._intersect_status = BloomFilter.Intersect.NIL

    ## Queries

    # post: true when every hash bit of value is set
    def might_contain(self, value: str) -> bool:
        for index in range(self._hash_count):
            if not self._has_bit(self._hash(value, index)):
                return False
        return True

    def bit_len(self) -> int:
        return self._bit_len

    def hash_count(self) -> int:
        return self._hash_count

    ## Statuses

    def get_unite_status(self) -> int:
        return self._unite_status

    def get_intersect_status(self) -> int:
        return self._intersect_status

    def _compatible(self, other: "BloomFilter") -> bool:
        same_length = other.bit_len() == self._bit_len
        same_hashes = other.hash_count() == self._hash_count
        return same_length and same_hashes

    def _seed(self, index: int) -> int:
        if index == 0:
            return 17
        if index == 1:
            return 223
        return 17 + index * 206

    def _hash(self, value: str, index: int) -> int:
        total = 0
        seed = self._seed(index)
        for character in value:
            total = (total * seed + ord(character)) % self._bit_len
        return total

    def _set_bit(self, index: int) -> None:
        self._bits |= 1 << index

    def _has_bit(self, index: int) -> bool:
        return ((self._bits >> index) & 1) == 1


