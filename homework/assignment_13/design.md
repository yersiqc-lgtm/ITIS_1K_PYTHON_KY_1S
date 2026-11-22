# библиотека

- cущности: book, reader, library
- book:  title, author, year, issued; borrow(), return_book(), __str__()
- reader: name,  books; take(book), give_back(book); MAX_BOOKS = 3
- library:  books, readers; add_book(), add_reader(), find_by_author(), available(), give(), take_back()
