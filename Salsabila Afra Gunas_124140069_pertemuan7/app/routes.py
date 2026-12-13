# Batas 9 digit mencegah id yang melebihi rentang INTEGER di database
ID = r"{id:\d{1,9}}"


def includeme(config):
    config.add_route("categories", "/api/categories")
    config.add_route("category", "/api/categories/" + ID)
    config.add_route("books", "/api/books")
    config.add_route("book", "/api/books/" + ID)
