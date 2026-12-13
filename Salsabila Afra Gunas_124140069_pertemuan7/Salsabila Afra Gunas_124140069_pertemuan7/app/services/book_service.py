from sqlalchemy import select
from sqlalchemy.orm import joinedload

from ..models import Book, Category
from .common import commit
from .exceptions import ConflictError, NotFoundError


def list_books(session):
    # joinedload: ambil kategori sekaligus agar tidak query berulang (N+1)
    query = select(Book).options(joinedload(Book.category)).order_by(Book.id)
    return session.scalars(query).all()


def get_book(session, book_id):
    book = session.get(Book, book_id)
    if book is None:
        raise NotFoundError("Buku tidak ditemukan.")
    return book


def _check_rules(session, data, ignore_id=None):
    """Kategori harus ada dan ISBN tidak boleh dipakai buku lain."""
    if session.get(Category, data["category_id"]) is None:
        raise NotFoundError("Kategori tidak ditemukan.")
    query = select(Book).where(Book.isbn == data["isbn"])
    if ignore_id is not None:
        query = query.where(Book.id != ignore_id)
    if session.scalars(query).first():
        raise ConflictError("ISBN sudah digunakan.")


def create_book(session, data):
    _check_rules(session, data)
    book = Book(**data)
    session.add(book)
    commit(session)
    return book


def update_book(session, book_id, data):
    book = get_book(session, book_id)
    _check_rules(session, data, ignore_id=book.id)
    for key, value in data.items():
        setattr(book, key, value)
    commit(session)
    return book


def delete_book(session, book_id):
    session.delete(get_book(session, book_id))
    commit(session)
