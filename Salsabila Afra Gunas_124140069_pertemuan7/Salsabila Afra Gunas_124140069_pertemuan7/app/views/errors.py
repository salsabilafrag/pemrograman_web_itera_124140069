"""Mengubah exception menjadi respons JSON yang seragam."""
from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.view import exception_view_config

from ..services.exceptions import ConflictError, NotFoundError


def _error(request, status, message, details=None):
    request.response.status_code = status
    body = {"error": message}
    if details:
        body["details"] = details
    return body


@exception_view_config(ValidationError, renderer="json")
def validation_error(exc, request):
    return _error(request, 400, "Validasi gagal.", exc.messages)


@exception_view_config(HTTPBadRequest, renderer="json")
def bad_request(exc, request):
    return _error(request, 400, exc.detail)


@exception_view_config(NotFoundError, renderer="json")
def not_found(exc, request):
    return _error(request, 404, str(exc))


@exception_view_config(HTTPNotFound, renderer="json")
def route_not_found(exc, request):
    return _error(request, 404, "Endpoint tidak ditemukan.")


@exception_view_config(ConflictError, renderer="json")
def conflict(exc, request):
    return _error(request, 409, str(exc))
