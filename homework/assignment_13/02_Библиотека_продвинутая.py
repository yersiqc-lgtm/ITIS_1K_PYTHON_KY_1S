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

class Library:
    def __init__(self): self.books, self.readers = [], []
    def add_book(self, book): self.books.append(book)
    def add_reader(self, reader): self.readers.append(reader)
    def find_by_author(self, author): return [b for b in self.books if b.author == author]
    def available(self): return [b for b in self.books if not b.issued]
    def give(self, title, reader):
        return next((reader.take(b) for b in self.books if b.title == title and not b.issued), False)
    def take_back(self, title, reader):
        return next((reader.give_back(b) for b in reader.books if b.title == title), False)

if __name__ == "__main__":
    lib = Library(); r = Reader("Аня")
    b = Book("Война и мир", "Толстой", 1869)
    lib.add_reader(r); lib.add_book(b)
    assert lib.find_by_author("Толстой") == [b] and lib.available() == [b]
    assert lib.give("Война и мир", r) and not lib.give("Война и мир", r)
    assert lib.available() == [] and lib.take_back("Война и мир", r)
    assert lib.available() == [b] and not lib.take_back("Война и мир", r)
