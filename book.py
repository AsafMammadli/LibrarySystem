class Book:
    def __init__(self, book_id, title, author, year, category, is_available=True):
        self.book_id = str(book_id)
        self.title = title
        self.author = author
        self.year = int(year)
        self.category = category
        self.is_available = is_available

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "category": self.category,
            "is_available": self.is_available
        }

    @staticmethod
    def from_dict(data):
        return Book(
            book_id=data["book_id"],
            title=data["title"],
            author=data["author"],
            year=data["year"],
            category=data["category"],
            is_available=data.get("is_available", True)
        )