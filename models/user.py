from collections import deque

class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.library = set()
        self.read_history = deque(maxlen=20)
        self.current_book = None

    def start_reading(self, book_id):
        self.current_book = book_id
        self.read_history.append(book_id)

    def add_to_library(self, book_id):
        self.library.add(book_id)
