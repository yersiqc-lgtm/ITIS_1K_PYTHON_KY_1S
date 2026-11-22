from importlib import import_module
m = import_module("02_Библиотека_продвинутая")
lib = m.Library()
readers = [m.Reader(n) for n in ("Аня", "Боря", "Вера")]
books = [m.Book(*x) for x in (("Война и мир", "Толстой", 1869), ("Анна Каренина", "Толстой", 1877), ("Преступление и наказание", "Достоевский", 1866), ("Идиот", "Достоевский", 1869), ("Евгений Онегин", "Пушкин", 1833))]
for r in readers: lib.add_reader(r)
for b in books: lib.add_book(b)
assert lib.give("Война и мир", readers[0])
assert lib.give("Идиот", readers[1])
assert lib.take_back("Война и мир", readers[0])
assert len(lib.available()) == 4 and len(lib.find_by_author("Толстой")) == 2
for b in lib.books: print(b, "— выдана" if b.issued else "— свободна")
