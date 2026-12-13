from pyramid.httpexceptions import HTTPBadRequest


def load_body(request, schema):
    """Membaca body JSON lalu memvalidasinya dengan schema Marshmallow."""
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest("Body harus berupa JSON yang valid.")
    return schema.load(payload)


def path_id(request):
    return int(request.matchdict["id"])
