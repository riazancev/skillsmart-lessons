import unittest

from bloom_filter import BloomFilter


class BloomFilterTests(unittest.TestCase):

    def test_add_and_clear(self) -> None:
        bloom = BloomFilter(32, 2)
        self.assertFalse(bloom.might_contain(""))
        bloom.add("a")
        bloom.add("a")
        bloom.add("")
        self.assertTrue(bloom.might_contain("a"))
        self.assertTrue(bloom.might_contain(""))
        bloom.clear()
        self.assertFalse(bloom.might_contain("a"))
        self.assertEqual(bloom.get_unite_status(), BloomFilter.Unite.NIL)

    def test_bounds_and_false_positive(self) -> None:
        tiny = BloomFilter(0, 0)
        self.assertEqual(tiny.bit_len(), 1)
        self.assertEqual(tiny.hash_count(), 1)
        tiny.add("present")
        self.assertTrue(tiny.might_contain("present"))
        self.assertTrue(tiny.might_contain("absent"))

    def test_unite(self) -> None:
        left = BloomFilter(32, 2)
        right = BloomFilter(32, 2)
        left.add("a")
        right.add("b")
        left.unite(right)
        self.assertEqual(left.get_unite_status(), BloomFilter.Unite.OK)
        self.assertTrue(left.might_contain("b"))
        self.assertFalse(right.might_contain("a"))
        left.unite(BloomFilter(16, 2))
        self.assertEqual(left.get_unite_status(), BloomFilter.Unite.ERR)
        self.assertTrue(left.might_contain("a"))

    def test_intersect(self) -> None:
        left = BloomFilter(32, 2)
        right = BloomFilter(32, 2)
        left.add("a")
        left.add("b")
        right.add("b")
        left.intersect(right)
        self.assertEqual(left.get_intersect_status(), BloomFilter.Intersect.OK)
        self.assertFalse(left.might_contain("a"))
        self.assertTrue(left.might_contain("b"))
        left.intersect(BloomFilter(32, 1))
        self.assertEqual(left.get_intersect_status(), BloomFilter.Intersect.ERR)
        self.assertTrue(left.might_contain("b"))


if __name__ == "__main__":
    unittest.main()


