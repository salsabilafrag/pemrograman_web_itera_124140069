from pyramid.response import Response
from pyramid.view import view_config

from ..schemas import BookSchema
from ..services import book_service
from .common import load_body, path_id

book_schema = BookSchema()


@view_config(route_name="books", request_method="GET", renderer="json")
def list_books(request):
    books = book_service.list_books(request.dbsession)
    return {"data": book_schema.dump(books, many=True)}


@view_config(route_name="books", request_method="POST", renderer="json")
def create_book(request):
    data = load_body(request, book_schema)
    book = book_service.create_book(request.dbsession, data)
    request.response.status_code = 201
    return {"data": book_schema.dump(book)}


@view_config(route_name="book", request_method="GET", renderer="json")
def get_book(request):
    book = book_service.get_book(request.dbsession, path_id(request))
    return {"data": book_schema.dump(book)}


@view_config(route_name="book", request_method="PUT", renderer="json")
def update_book(request):
    data = load_body(request, book_schema)
    book = book_service.update_book(request.dbsession, path_id(request), data)
    return {"data": book_schema.dump(book)}


@view_config(route_name="book", request_method="DELETE")
def delete_book(request):
    book_service.delete_book(request.dbsession, path_id(request))
    return Response(status=204)
