import unittest
from library import Library

class TestLibrarySystem(unittest.TestCase):
    def setUp(self):
        self.lib = Library()
        self.lib.books = []
        self.lib.members = []

    def test_add_book(self):
        self.lib.add_book("B1", "1984", "George Orwell", "1949", "Dystopian")
        self.assertEqual(len(self.lib.books), 1)
        self.assertEqual(self.lib.books[0].title, "1984")

    def test_add_duplicate_book(self):
        self.lib.add_book("B1", "1984", "George Orwell", "1949", "Dystopian")
        with self.assertRaises(ValueError):
            self.lib.add_book("B1", "Animal Farm", "George Orwell", "1945", "Dystopian")

    def test_add_member(self):
        self.lib.add_member("M1", "Ali Mammadov", "123456789", "ali@gmail.com")
        self.assertEqual(len(self.lib.members), 1)

    def test_borrow_and_return_book(self):
        self.lib.add_book("B1", "1984", "George Orwell", "1949", "Dystopian")
        self.lib.add_member("M1", "Ali Mammadov", "123456789", "ali@gmail.com")

        self.lib.borrow_book("M1", "B1")
        self.assertFalse(self.lib.books[0].is_available)
        self.assertIn("B1", self.lib.members[0].borrowed_books)

        self.lib.return_book("M1", "B1")
        self.assertTrue(self.lib.books[0].is_available)
        self.assertNotIn("B1", self.lib.members[0].borrowed_books)

    def test_search_books(self):
        self.lib.add_book("B1", "Python Crash Course", "Eric Matthes", "2019", "Tech")
        results = self.lib.search_books("python")
        self.assertEqual(len(results), 1)

if __name__ == "__main__":
    unittest.main()