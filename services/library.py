class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book):
        self.books[book.book_id] = book

    def remove_book(self, book_id):
        if book_id in self.books:
            del self.books[book_id]

    def search_by_title(self, keyword):
        result = []
        for book in self.books.values():
            if keyword.lower() in book.title.lower():
                result.append(book)
        return result

    def search_by_author(self, author):
        return [b for b in self.books.values() if b.author.lower() == author.lower()]
