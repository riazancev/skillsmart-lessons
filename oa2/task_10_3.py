import unittest

from task_10 import Any, General, Item


class Task10Tests(unittest.TestCase):
    def test_general_clone_is_final(self) -> None:
        self.assertTrue(getattr(General.clone, "__final__", False))
        self.assertTrue(getattr(General.real_type, "__final__", False))

    def test_any_keeps_closed_methods(self) -> None:
        item = Any()
        self.assertIs(item.real_type(), Any)
        cloned = item.clone()
        self.assertIs(cloned.real_type(), Any)
        self.assertIsNot(cloned, item)

    def test_item_overrides_open_label(self) -> None:
        self.assertEqual(Any().label(), "any")
        self.assertEqual(Item().label(), "item")


if __name__ == "__main__":
    unittest.main()
