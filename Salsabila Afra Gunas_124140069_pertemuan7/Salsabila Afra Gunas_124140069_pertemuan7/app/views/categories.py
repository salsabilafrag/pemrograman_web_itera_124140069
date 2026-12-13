from pyramid.response import Response
from pyramid.view import view_config

from ..schemas import CategoryDetailSchema, CategorySchema
from ..services import category_service
from .common import load_body, path_id

category_schema = CategorySchema()
category_detail_schema = CategoryDetailSchema()


@view_config(route_name="categories", request_method="GET", renderer="json")
def list_categories(request):
    categories = category_service.list_categories(request.dbsession)
    return {"data": category_schema.dump(categories, many=True)}


@view_config(route_name="categories", request_method="POST", renderer="json")
def create_category(request):
    data = load_body(request, category_schema)
    category = category_service.create_category(request.dbsession, data)
    request.response.status_code = 201
    return {"data": category_schema.dump(category)}


@view_config(route_name="category", request_method="GET", renderer="json")
def get_category(request):
    category = category_service.get_category(request.dbsession, path_id(request))
    return {"data": category_detail_schema.dump(category)}


@view_config(route_name="category", request_method="PUT", renderer="json")
def update_category(request):
    data = load_body(request, category_schema)
    category = category_service.update_category(request.dbsession, path_id(request), data)
    return {"data": category_schema.dump(category)}


@view_config(route_name="category", request_method="DELETE")
def delete_category(request):
    category_service.delete_category(request.dbsession, path_id(request))
    return Response(status=204)
