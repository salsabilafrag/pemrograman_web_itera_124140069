import os

from dotenv import load_dotenv
from pyramid.config import Configurator
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


def main(global_config, engine=None, **settings):
    """Membuat aplikasi WSGI Pyramid.

    Parameter `engine` dipakai oleh unit test untuk menyuntikkan database SQLite.
    """
    if engine is None:
        load_dotenv()
        database_url = os.getenv("DATABASE_URL")
        if not database_url:
            raise RuntimeError("DATABASE_URL belum diatur. Salin .env.example menjadi .env")
        engine = create_engine(database_url)

    session_factory = sessionmaker(bind=engine)

    def dbsession(request):
        session = session_factory()
        request.add_finished_callback(lambda request: session.close())
        return session

    with Configurator(settings=settings) as config:
        config.add_request_method(dbsession, reify=True)
        config.include(".routes")
        config.scan(".views")
        return config.make_wsgi_app()
