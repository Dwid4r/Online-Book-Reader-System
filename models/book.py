class Book:
    def __init__(self, book_id, title, author, pages):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.pages = pages
        self.read_count = 0
        self.rating_sum = 0
        self.rating_count = 0

    def add_read(self):
        self.read_count += 1

    def add_rating(self, rating):
        self.rating_sum += rating
        self.rating_count += 1

    def average_rating(self):
        if self.rating_count == 0:
            return 0
        return round(self.rating_sum / self.rating_count, 2)

    def __repr__(self):
        return f"{self.title} by {self.author}"

