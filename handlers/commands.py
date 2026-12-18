from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from database import db

router_commands = Router()


@router_commands.message(Command('start'))
async def start_handler(message: Message):
    await message.answer(
        'Привет! Добро пожаловать в каталог книг! 📚')

@router_commands.message(Command('books'))
async def books_handler(message: Message):
    books = await db.get_books_db()
    check = bool(books)

    if check:
        for book in books:
            await message.answer(
                f"Номер: {book[0]}\n"
                f"Название: {book[1]}\n"
                f"Автор: {book[2]}\n"
                f"жанр: {book[3]}")
    else:
        await message.answer('Каталог книг пока пуст.')