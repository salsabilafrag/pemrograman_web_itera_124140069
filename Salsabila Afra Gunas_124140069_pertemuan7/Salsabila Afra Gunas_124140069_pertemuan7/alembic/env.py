import os

from dotenv import load_dotenv
from sqlalchemy import create_engine

from alembic import context
from app.models import Base

load_dotenv()
database_url = os.environ["DATABASE_URL"]
target_metadata = Base.metadata

if context.is_offline_mode():
    context.configure(url=database_url, target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()
else:
    with create_engine(database_url).connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()
