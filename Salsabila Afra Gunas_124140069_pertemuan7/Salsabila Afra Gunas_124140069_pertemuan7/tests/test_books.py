def test_book_crud(client, category, book_payload):
    created = client.post_json("/api/books", book_payload, status=201).json["data"]
    assert created["category"] == {"id": category["id"], "name": "Novel"}
    url = f"/api/books/{created['id']}"

    assert len(client.get("/api/books", status=200).json["data"]) == 1
    assert client.get(url, status=200).json["data"]["title"] == "Laskar Pelangi"

    updated = client.put_json(url, {**book_payload, "stock": 10}, status=200)
    assert updated.json["data"]["stock"] == 10

    client.delete(url, status=204)
    client.get(url, status=404)


def test_category_detail_includes_books(client, category, book_payload):
    client.post_json("/api/books", book_payload, status=201)
    detail = client.get(f"/api/categories/{category['id']}", status=200).json["data"]
    assert [b["title"] for b in detail["books"]] == ["Laskar Pelangi"]


def test_create_book_invalid_data(client, book_payload):
    bad = {**book_payload, "isbn": "123", "stock": -1, "year": 3000}
    response = client.post_json("/api/books", bad, status=400)
    assert {"isbn", "stock", "year"} <= set(response.json["details"])


def test_create_book_unknown_category(client, book_payload):
    client.post_json("/api/books", {**book_payload, "category_id": 999}, status=404)


def test_duplicate_isbn(client, book_payload):
    client.post_json("/api/books", book_payload, status=201)
    client.post_json("/api/books", book_payload, status=409)


def test_invalid_json(client):
    client.post("/api/books", "{salah", content_type="application/json", status=400)
