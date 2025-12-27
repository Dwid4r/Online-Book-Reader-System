from models.book import Book
from models.user import User
from services.library import Library
from services.analytics import Analytics

class OnlineBookReaderSystem:
    def __init__(self):
        self.users = {}
        self.library = Library()
        self.analytics = Analytics()

    def add_user(self, user_id, name):
        self.users[user_id] = User(user_id, name)

    def add_book(self, book_id, title, author, pages):
        book = Book(book_id, title, author, pages)
        self.library.add_book(book)

    def read_book(self, user_id, book_id):
        if user_id not in self.users:
            return False
        if book_id not in self.library.books:
            return False

        user = self.users[user_id]
        book = self.library.books[book_id]

        book.add_read()
        user.start_reading(book_id)
        user.add_to_library(book_id)

        self.analytics.record_read(book)
        return True

    def rate_book(self, user_id, book_id, rating):
        if book_id in self.library.books:
            self.library.books[book_id].add_rating(rating)

    def get_top_books(self, k):
        return self.analytics.top_k_books(k)
