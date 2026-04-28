"""
Unidad 1 — Requests básico
Ejercicio: completa los assert que faltan marcados con TODO
Correr: pytest test_u1.py -v
"""
import requests
import pytest

BASE = "https://jsonplaceholder.typicode.com"


# ── GET ───────────────────────────────────────────────────────
def test_get_post():
    response = requests.get(f"{BASE}/posts/1")

    assert response.status_code == 200

    post = response.json()
    assert post["id"] == 1
    assert isinstance(post["title"], str)    # el título es un string
    assert isinstance(post["body"], str)     # el body es un string
    assert post["userId"] == 1


def test_get_todos_los_posts():
    response = requests.get(f"{BASE}/posts")

    assert response.status_code == 200

    posts = response.json()
    assert isinstance(posts, list)
    assert len(posts) == 100
    # TODO: verifica que hay exactamente 100 posts


def test_get_post_no_existe():
    response = requests.get(f"{BASE}/posts/9999")
    assert response.status_code == 404
    # TODO: verifica el status code correcto para "no encontrado"


# ── POST ──────────────────────────────────────────────────────
def test_post_crear():
    nuevo = {
        "title": "Aprendiendo Requests",
        "body": "Con pytest y python",
        "userId": 1
    }
    response = requests.post(f"{BASE}/posts", json=nuevo)
    assert response.status_code == 201
    # TODO: verifica el status code de "creado"

    creado = response.json()
    assert creado["title"] == "Aprendiendo Requests"
    assert "id" in creado  # la respuesta debe incluir un campo "id" con el nuevo post creado
    # TODO: verifica que la respuesta tiene un campo "id"


# ── PUT ───────────────────────────────────────────────────────
def test_put_actualizar():
    datos = {
        "id": 1,
        "title": "Título nuevo",
        "body": "Body nuevo",
        "userId": 1
    }
    response = requests.put(f"{BASE}/posts/1", json=datos)

    assert response.status_code == 200
    assert response.json()["title"] == "Título nuevo"
    # TODO: verifica que el title en la respuesta es "Título nuevo"


# ── DELETE ────────────────────────────────────────────────────
def test_delete():
    response = requests.delete(f"{BASE}/posts/1")
    assert response.status_code == 200
    # TODO: verifica el status code correcto


# ── RESPONSE OBJECT ───────────────────────────────────────────
def test_response_ok():
    response = requests.get(f"{BASE}/posts/1")

    # .ok es True cuando status_code < 400
    assert response.ok is True

def test_response_not_ok():
    response = requests.get(f"{BASE}/posts/9999")
    assert response.ok is False
    # TODO: verifica que response.ok es False


def test_response_es_json():
    response = requests.get(f"{BASE}/posts/1")

    # El Content-Type debe indicar que es JSON
    assert "application/json" in response.headers["Content-Type"]