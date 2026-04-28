"""
Unidad 5 — Requests + Pytest profesional
Correr: pytest test_u5.py -v
Requiere: conftest.py en la misma carpeta
"""
import pytest
import requests


# ── SESSION + FIXTURE ─────────────────────────────────────────
def test_session_tiene_headers(api):
    """Verifica que la session tiene los headers configurados."""
    assert "Content-Type" in api.headers
    assert api.headers["Content-Type"] == "application/json"

def test_session_get(api):
    response = api.get(f"{api.base_url}/posts/1")

    response.raise_for_status()
    assert response.status_code == 200
    assert response.json()["id"] == 1
    # TODO: verifica status code 200
    # TODO: verifica que response.json()["id"] == 1

def test_session_post(api, post_data):
    response = api.post(f"{api.base_url}/posts", json=post_data)

    response.raise_for_status()
    assert response.status_code == 201
    assert response.json()["title"] == post_data["title"]
    # TODO: verifica status code 201
    # TODO: verifica que response.json()["title"] == post_data["title"]


# ── PARAMETRIZE + SESSION ─────────────────────────────────────
@pytest.mark.parametrize("post_id", [1, 2, 3, 4, 5])
def test_posts_existen(api, post_id):
    response = api.get(f"{api.base_url}/posts/{post_id}")

    response.raise_for_status()
    assert response.json()["id"] == post_id
    # TODO: verifica que response.json()["id"] == post_id


@pytest.mark.parametrize("user_id, expected_name", [
    (1, "Leanne Graham"),
    (2, "Ervin Howell"),
    (3, "Clementine Bauch"),
])
def test_usuarios_nombres(api, user_id, expected_name):
    response = api.get(f"{api.base_url}/users/{user_id}")

    response.raise_for_status()
    assert response.json()["name"] == expected_name
    # TODO: verifica que response.json()["name"] == expected_name


# ── FIXTURE POST_DATA ─────────────────────────────────────────
def test_crear_y_verificar(api, post_data):
    """Crea un post y verifica que todos los campos llegaron."""
    response = api.post(f"{api.base_url}/posts", json=post_data)

    response.raise_for_status()
    creado = response.json()
    assert creado["title"] == post_data["title"]
    assert creado["body"] == post_data["body"]  
    assert creado["userId"] == post_data["userId"]
    assert "id" in creado
    # TODO: verifica que creado["title"] == post_data["title"]
    # TODO: verifica que creado["body"] == post_data["body"]
    # TODO: verifica que creado["userId"] == post_data["userId"]
    # TODO: verifica que "id" in creado


# ── PATRON COMPLETO ───────────────────────────────────────────
def test_flujo_completo(api, post_data):
    """
    Flujo real de QA:
    1. Crear un recurso
    2. Verificar que se creó
    3. Actualizarlo
    4. Verificar la actualización
    5. Eliminarlo
    6. Verificar que se eliminó
    """
    BASE = api.base_url

    # 1. Crear
    response = api.post(f"{BASE}/posts", json=post_data)
    response.raise_for_status()
    assert response.status_code == 201
    post_id = response.json()["id"]

    # 2. Leer — usamos id fijo porque jsonplaceholder no persiste
    response = api.get(f"{BASE}/posts/1")
    response.raise_for_status()
    assert response.status_code == 200

    # 3. Actualizar
    post_data["title"] = "Título actualizado"
    response = api.put(f"{BASE}/posts/1", json=post_data)
    response.raise_for_status()
    assert response.json()["title"] == "Título actualizado"

    # 4. Eliminar
    response = api.delete(f"{BASE}/posts/1")
    response.raise_for_status()
    assert response.status_code == 200