import unittest

from task_9 import Any, General


class Item(Any):
    def __init__(self, title: str, nested: "Item | None" = None) -> None:
        self.title = title
        self.nested = nested


class Pack(Any):
    def __init__(
        self,
        items: list[Item],
        pair: tuple[Item, Item],
        by_name: dict[str, Item],
    ) -> None:
        self.items = items
        self.pair = pair
        self.by_name = by_name


class Task9Tests(unittest.TestCase):
    def test_empty_any_type(self) -> None:
        item = Any()
        self.assertTrue(item.is_type(General))
        self.assertIs(item.real_type(), Any)

    def test_clone_keeps_nested_copy(self) -> None:
        original = Item("outer", Item("inner"))
        cloned = original.clone()
        cloned.nested.title = "changed"
        self.assertEqual(original.nested.title, "inner")

    def test_deep_equals_and_copy(self) -> None:
        left = Item("box", Item("same"))
        right = Item("box", Item("same"))
        self.assertFalse(left.equals(right))
        self.assertTrue(left.equals(right, deep=True))
        target = Item("other")
        target.copy_from(left, deep=True)
        self.assertTrue(target.equals(left, deep=True))

    def test_deep_equals_walks_containers(self) -> None:
        left_item = Item("same")
        right_item = Item("same")
        left = Pack([left_item], (left_item, left_item), {"a": left_item})
        right = Pack([right_item], (right_item, right_item), {"a": right_item})
        self.assertFalse(left.equals(right))
        self.assertTrue(left.equals(right, deep=True))
        cloned = left.clone()
        self.assertTrue(cloned.equals(left, deep=True))

    def test_serialize_roundtrip(self) -> None:
        original = Item("pack", Item("leaf"))
        restored = Any.deserialize(original.serialize())
        self.assertTrue(original.equals(restored, deep=True))
        self.assertIn("pack", original.to_text())


if __name__ == "__main__":
    unittest.main()
