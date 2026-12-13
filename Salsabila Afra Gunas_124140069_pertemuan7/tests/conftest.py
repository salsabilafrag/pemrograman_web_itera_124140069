import pytest
from sqlalchemy import create_engine, event
from sqlalchemy.pool import StaticPool
from webtest import TestApp

from app import main
from app.models import Base


@pytest.fixture
def client():
    """Aplikasi dengan database SQLite di memori, baru untuk setiap test."""
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    event.listen(engine, "connect", lambda conn, _: conn.execute("PRAGMA foreign_keys=ON"))
    Base.metadata.create_all(engine)
    yield TestApp(main({}, engine=engine))
    engine.dispose()


@pytest.fixture
def category(client):
    response = client.post_json("/api/categories", {"name": "Novel"}, status=201)
    return response.json["data"]


@pytest.fixture
def book_payload(category):
    return {
        "title": "Laskar Pelangi",
        "author": "Andrea Hirata",
        "isbn": "9789793062792",
        "year": 2005,
        "stock": 3,
        "category_id": category["id"],
    }
