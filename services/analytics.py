import heapq

class Analytics:
    def __init__(self):
        self.heap = []

    def record_read(self, book):
        heapq.heappush(self.heap, (-book.read_count, book.book_id, book))

    def top_k_books(self, k):
        temp = list(self.heap)
        heapq.heapify(temp)

        result = []
        used = set()

        while temp and len(result) < k:
            _, _, book = heapq.heappop(temp)
            if book.book_id not in used:
                used.add(book.book_id)
                result.append(book)
        return result
