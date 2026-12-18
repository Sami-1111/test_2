import aiosqlite
from database import queries


async def create_tables():
    async with aiosqlite.connect('database/books.db') as db:
        await db.execute(queries.table_books)
        await db.execute(queries.table_books_detail)
        await db.commit()

async def add_book_db(book_id, name, author, genre):
    async with aiosqlite.connect('database/books.db') as db:
        await db.execute(
            queries.insert_book,
            (book_id, name, author))

        await db.execute(
            queries.insert_book_detail,
            (book_id, genre))

        await db.commit()


async def get_books_db():
    async with aiosqlite.connect('database/books.db') as db:
        cursor = await db.execute(queries.get_books)
        result = await cursor.fetchall()

        return result