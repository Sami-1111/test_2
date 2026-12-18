from aiogram.fsm.state import State, StatesGroup
from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from database import db

router_fsm = Router()
    
class AddBook(StatesGroup):
    book_id = State()
    name = State()
    author = State()
    genre = State()


@router_fsm.message(Command('add_book'))
async def add_book_handler(message: Message, state: FSMContext):
    await message.answer('Введите номер книги:')
    await state.set_state(AddBook.book_id)

@router_fsm.message(AddBook.book_id)
async def add_book_id(message: Message, state: FSMContext):
    check = message.text.isdigit()

    if check:
        await state.update_data(book_id=int(message.text))
        await message.answer('Введите название книги:')
        await state.set_state(AddBook.name)
    else:
        await message.answer('Введите номер книги числом!')


@router_fsm.message(AddBook.name)
async def add_book_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer('Введите автора книги:')
    await state.set_state(AddBook.author)


@router_fsm.message(AddBook.author)
async def add_book_author(message: Message, state: FSMContext):
    await state.update_data(author=message.text)
    await message.answer('Введите жанр книги:')
    await state.set_state(AddBook.genre)


@router_fsm.message(AddBook.genre)
async def add_book_genre(message: Message, state: FSMContext):
    await state.update_data(genre=message.text)

    data = await state.get_data()

    await message.answer(
        f"Номер книги: {data['book_id']}\n"
        f"Название: {data['name']}\n"
        f"Автор: {data['author']}\n"
        f"жанр: {data['genre']}")
    await db.add_book_db(
        book_id=data['book_id'],
        name=data['name'],
        author=data['author'],
        genre=data['genre'])

    await state.clear()