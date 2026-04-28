"""
Unidad 3 — Query params y body
Correr: pytest test_u3.py -v
"""
import requests
import pytest

BASE = "https://jsonplaceholder.typicode.com"
HTTPBIN = "https://httpbin.org"


# ── QUERY PARAMS ──────────────────────────────────────────────
def test_filtrar_posts_por_usuario():
    response = requests.get(f"{BASE}/posts", params={"userId": 1})

    assert response.status_code == 200

    posts = response.json()
    assert isinstance(posts, list)
    # Todos los posts deben ser del userId 1
    for post in posts:
        assert post["userId"] == 1

def test_filtrar_comentarios_por_post():
    response = requests.get(f"{BASE}/comments", params={"postId": 1})

    assert response.status_code == 200

    comentarios = response.json()
    assert isinstance(comentarios, list)
    for comentario in comentarios:
        assert comentario["postId"] == 1
    # TODO: verifica que es una lista
    # TODO: verifica que todos los comentarios tienen postId == 1

def test_params_construye_url_correcta():
    # httpbin.org/get devuelve los params que mandaste
    response = requests.get(
        f"{HTTPBIN}/get",
        params={"nombre": "Ana", "edad": 25}
    )

    assert response.status_code == 200

    data = response.json()
    assert data["args"]["nombre"] == "Ana"
    assert data["args"]["edad"] == "25"  # ojo: llega como string
    # Los params deben aparecer en data["args"]
    # TODO: verifica que data["args"]["nombre"] == "Ana"
    # TODO: verifica que data["args"]["edad"] == "25"  # ojo: llega como string


# ── BODY — JSON ───────────────────────────────────────────────
def test_post_con_json_body():
    body = {
        "title": "Unidad 3",
        "body": "Aprendiendo query params",
        "userId": 1
    }
    response = requests.post(f"{BASE}/posts", json=body)

    assert response.status_code == 201

    # TODO: verifica status code 201

    creado = response.json()
    assert creado["title"] == "Unidad 3"
    assert "id" in creado
    # TODO: verifica que creado["title"] == "Unidad 3"
    # TODO: verifica que "id" in creado

def test_put_reemplaza_completo():
    body = {
        "id": 1,
        "title": "Reemplazado completo",
        "body": "Todo el recurso fue reemplazado",
        "userId": 1
    }
    response = requests.put(f"{BASE}/posts/1", json=body)

    assert response.status_code == 200

    actualizado = response.json()
    assert actualizado["title"] == "Reemplazado completo"
    # TODO: verifica que actualizado["title"] == "Reemplazado completo"


# ── BODY — FORM DATA ──────────────────────────────────────────
def test_post_form_data():
    # httpbin.org/post devuelve el body que mandaste
    response = requests.post(
        f"{HTTPBIN}/post",
        data={"username": "uriel", "curso": "pytest"}
    )

    assert response.status_code == 200

    data = response.json()
    # Form data aparece en data["form"]
    assert data["form"]["username"] == "uriel"
    assert data["form"]["curso"] == "pytest"
    # TODO: verifica que data["form"]["username"] == "uriel"
    # TODO: verifica que data["form"]["curso"] == "pytest"

def test_post_json_vs_form():
    # Cuando mandas json= el Content-Type es application/json
    response_json = requests.post(f"{HTTPBIN}/post", json={"key": "value"})
    response_form = requests.post(f"{HTTPBIN}/post", data={"key": "value"})

    # El Content-Type del request aparece en data["headers"]
    data_json = response_json.json()
    data_form = response_form.json()
    
    assert "application/json" in data_json["headers"]["Content-Type"]
    assert "application/x-www-form-urlencoded" in data_form["headers"]["Content-Type"]
    # TODO: verifica que "application/json" in data_json["headers"]["Content-Type"]
    # TODO: verifica que "application/x-www-form-urlencoded" in data_form["headers"]["Content-Type"]