def test_create_and_list_category(client):
    client.post_json("/api/categories", {"name": "  Sains  "}, status=201)
    response = client.get("/api/categories", status=200)
    assert [c["name"] for c in response.json["data"]] == ["Sains"]


def test_create_category_invalid_name(client):
    response = client.post_json("/api/categories", {"name": "  a "}, status=400)
    assert "name" in response.json["details"]


def test_duplicate_category_name(client, category):
    client.post_json("/api/categories", {"name": "NOVEL"}, status=409)


def test_update_category(client, category):
    url = f"/api/categories/{category['id']}"
    response = client.put_json(url, {"name": "Fiksi"}, status=200)
    assert response.json["data"]["name"] == "Fiksi"


def test_delete_category(client, category):
    url = f"/api/categories/{category['id']}"
    client.delete(url, status=204)
    client.get(url, status=404)


def test_cannot_delete_category_with_books(client, category, book_payload):
    client.post_json("/api/books", book_payload, status=201)
    client.delete(f"/api/categories/{category['id']}", status=409)
