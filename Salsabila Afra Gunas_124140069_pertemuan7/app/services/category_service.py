from sqlalchemy import func, select

from ..models import Category
from .common import commit
from .exceptions import ConflictError, NotFoundError


def list_categories(session):
    return session.scalars(select(Category).order_by(Category.id)).all()


def get_category(session, category_id):
    category = session.get(Category, category_id)
    if category is None:
        raise NotFoundError("Kategori tidak ditemukan.")
    return category


def _ensure_unique_name(session, name, ignore_id=None):
    """Nama kategori tidak boleh sama, tanpa membedakan huruf besar/kecil."""
    query = select(Category).where(func.lower(Category.name) == name.lower())
    if ignore_id is not None:
        query = query.where(Category.id != ignore_id)
    if session.scalars(query).first():
        raise ConflictError("Nama kategori sudah digunakan.")


def create_category(session, data):
    _ensure_unique_name(session, data["name"])
    category = Category(**data)
    session.add(category)
    commit(session)
    return category


def update_category(session, category_id, data):
    category = get_category(session, category_id)
    _ensure_unique_name(session, data["name"], ignore_id=category.id)
    for key, value in data.items():
        setattr(category, key, value)
    commit(session)
    return category


def delete_category(session, category_id):
    category = get_category(session, category_id)
    if category.books:
        raise ConflictError("Kategori masih memiliki buku sehingga tidak dapat dihapus.")
    session.delete(category)
    commit(session)
