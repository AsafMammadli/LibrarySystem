from book import Book
from user import Member
from file_manager import load_data, save_data

class Library:
    def __init__(self, books_file="data/books.json", members_file="data/members.json"):
        self.books_file, self.members_file = books_file, members_file
        self.load_all_data()

    def load_all_data(self):
        self.books = [Book.from_dict(b) for b in load_data(self.books_file)]
        self.members = [Member.from_dict(m) for m in load_data(self.members_file)]

    def save_all_data(self):
        save_data(self.books_file, [b.to_dict() for b in self.books])
        save_data(self.members_file, [m.to_dict() for m in self.members])

    def find_book_by_id(self, book_id):
        return next((b for b in self.books if b.book_id == str(book_id)), None)

    def find_member_by_id(self, member_id):
        return next((m for m in self.members if m.member_id == str(member_id)), None)

    def add_book(self, book_id, title, author, year, category):
        if self.find_book_by_id(book_id):
            raise ValueError("Book with this ID already exists!")
        self.books.append(Book(book_id, title, author, year, category))
        self.save_all_data()
        return True

    def delete_book(self, book_id):
        book = self.find_book_by_id(book_id)
        if not book:
            raise ValueError("Book not found!")
        if not book.is_available:
            raise ValueError("Cannot delete a borrowed book!")
        self.books.remove(book)
        self.save_all_data()
        return True

    def add_member(self, member_id, name, phone, email):
        if self.find_member_by_id(member_id):
            raise ValueError("Member with this ID already exists!")
        self.members.append(Member(member_id, name, phone, email))
        self.save_all_data()
        return True

    def delete_member(self, member_id):
        member = self.find_member_by_id(member_id)
        if not member:
            raise ValueError("Member not found!")
        if member.borrowed_books:
            raise ValueError("Cannot delete a member with borrowed books!")
        self.members.remove(member)
        self.save_all_data()
        return True

    def borrow_book(self, member_id, book_id):
        member, book = self.find_member_by_id(member_id), self.find_book_by_id(book_id)
        if not member:
            raise ValueError("Member not found!")
        if not book:
            raise ValueError("Book not found!")
        if not book.is_available:
            raise ValueError("Book is already borrowed!")
        book.is_available = False
        member.borrowed_books.append(book.book_id)
        self.save_all_data()
        return True

    def return_book(self, member_id, book_id):
        member, book = self.find_member_by_id(member_id), self.find_book_by_id(book_id)
        if not member or not book:
            raise ValueError("Member or book not found!")
        if book.book_id not in member.borrowed_books:
            raise ValueError("Book was not borrowed by this member!")
        book.is_available = True
        member.borrowed_books.remove(book.book_id)
        self.save_all_data()
        return True

    def search_books(self, query):
        q = str(query).lower()
        return [b for b in self.books if any(q in str(getattr(b, attr)).lower() for attr in ['book_id', 'title', 'author', 'category'])]

    def sort_books(self, criterion):
        sort_keys = {
            "title_az": lambda b: b.title.lower(),
            "author_az": lambda b: b.author.lower(),
            "year_asc": lambda b: b.year,
            "year_desc": lambda b: b.year
        }
        if criterion in sort_keys:
            return sorted(self.books, key=sort_keys[criterion], reverse=(criterion == "year_desc"))
        return self.books