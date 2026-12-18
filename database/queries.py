table_books = """
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER,
        name TEXT,
        author TEXT)"""

table_books_detail = """
    CREATE TABLE IF NOT EXISTS books_detail (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER,
        genre TEXT)"""


insert_book = """INSERT INTO books (book_id, name, author)
    VALUES (?, ?, ?)"""


insert_book_detail = """ INSERT INTO books_detail (book_id, genre)
    VALUES (?, ?)"""


get_books = """SELECT books.book_id, books.name, books.author, books_detail.genre
    FROM books
    INNER JOIN books_detail
    ON books.book_id = books_detail.book_id"""