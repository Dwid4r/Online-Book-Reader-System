from core.system import OnlineBookReaderSystem

system = OnlineBookReaderSystem()

system.add_user(1, "Yousef")
system.add_user(2, "Ahmed")

system.add_book(101, "Clean Code", "Robert Martin", 450)
system.add_book(102, "Algorithms", "CLRS", 1300)
system.add_book(103, "Design Patterns", "GoF", 395)

system.read_book(1, 101)
system.read_book(1, 101)
system.read_book(2, 102)
system.read_book(1, 103)

system.rate_book(1, 101, 5)
system.rate_book(2, 101, 4)

top_books = system.get_top_books(2)
for book in top_books:
    print(book, "Reads:", book.read_count, "Rating:", book.average_rating())
