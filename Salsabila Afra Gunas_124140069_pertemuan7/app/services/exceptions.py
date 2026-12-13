class NotFoundError(Exception):
    """Data yang diminta tidak ada (HTTP 404)."""


class ConflictError(Exception):
    """Operasi melanggar aturan bisnis (HTTP 409)."""
