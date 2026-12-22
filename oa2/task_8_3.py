import unittest

from task_8 import Cat, CatShelter, LinkedList, apply_linked, titles, walk


class Task8Tests(unittest.TestCase):
    def test_titles_empty_sequence(self) -> None:
        self.assertEqual(titles([]), [])

    def test_cat_shelter_returns_cat(self) -> None:
        self.assertEqual(CatShelter().adopt().title(), "кот")

    def test_titles_accepts_cats_as_animals(self) -> None:
        cats: list[Cat] = [Cat()]
        self.assertEqual(titles(cats), ["кот"])

    def test_contravariant_handler_on_linked_list(self) -> None:
        self.assertEqual(apply_linked(walk, LinkedList()), "связный")


if __name__ == "__main__":
    unittest.main()
