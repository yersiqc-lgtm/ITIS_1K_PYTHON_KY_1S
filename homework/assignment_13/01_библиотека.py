class Book:
    def __init__(self, title, author, year):
        self.title, self.author, self.year, self.issued = title, author, year, False
    def __str__(self): return f"{self.title} — {self.author} ({self.year})"
    def borrow(self):
        if self.issued: return False
        self.issued = True; return True
    def return_book(self):
        if not self.issued: return False
        self.issued = False; return True

class Reader:
    MAX_BOOKS = 3
    def __init__(self, name): self.name, self.books = name, []
    def take(self, book):
        if len(self.books) >= self.MAX_BOOKS or not book.borrow(): return False
        self.books.append(book); return True
    def give_back(self, book):
        if book not in self.books: return False
        book.return_book(); self.books.remove(book); return True

r, other = Reader("Аня"), Reader("Боря")
b = [Book(f"Книга {i}", "Автор", 2020) for i in range(4)]
assert str(Book("Война и мир", "Толстой", 1869)) == "Война и мир — Толстой (1869)"
assert r.take(b[0]) and b[0].issued and not other.take(b[0])
assert r.take(b[1]) and r.take(b[2]) and not r.take(b[3])
assert r.give_back(b[0]) and not b[0].issued and not r.give_back(b[0])
assert other.take(b[0])
