from sqlalchemy.exc import IntegrityError

from .exceptions import ConflictError


def commit(session):
    """Commit transaksi; pelanggaran constraint diubah menjadi ConflictError."""
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise ConflictError("Data bertentangan dengan data lain di database.")
