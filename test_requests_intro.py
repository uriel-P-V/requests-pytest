"""
Introducción a Requests + Pytest
API de prueba: https://jsonplaceholder.typicode.com
Instalar: pip install requests pytest
Correr:   pytest test_requests_intro.py -v
"""
import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"


# ─── FIXTURE: cliente reutilizable ───────────────────────────
@pytest.fixture
def api():
    """Devuelve la URL base — reutilizable en todos los tests."""
    return BASE_URL


# ─── GET — obtener datos ──────────────────────────────────────
def test_get_usuario(api):
    response = requests.get(f"{api}/users/1")

    # 1. Verificar status code
    assert response.status_code == 200

    # 2. Verificar que la respuesta es JSON
    usuario = response.json()

    # 3. Verificar campos del usuario
    assert usuario["id"] == 1
    assert usuario["name"] == "Leanne Graham"
    assert "@" in usuario["email"]  # tiene formato de email


def test_get_lista_posts(api):
    response = requests.get(f"{api}/posts")

    assert response.status_code == 200

    posts = response.json()
    assert isinstance(posts, list)   # es una lista
    assert len(posts) == 100         # tiene 100 posts


def test_get_recurso_no_existe(api):
    response = requests.get(f"{api}/users/9999")

    # Un usuario que no existe debe retornar 404
    assert response.status_code == 404


# ─── POST — crear datos ───────────────────────────────────────
def test_post_crear_post(api):
    nuevo_post = {
        "title": "Mi primer post",
        "body": "Contenido del post",
        "userId": 1
    }

    response = requests.post(f"{api}/posts", json=nuevo_post)

    # POST exitoso retorna 201 Created
    assert response.status_code == 201

    creado = response.json()
    assert creado["title"] == "Mi primer post"
    assert "id" in creado  # la API asignó un id


# ─── PUT — actualizar datos ───────────────────────────────────
def test_put_actualizar_post(api):
    datos_actualizados = {
        "id": 1,
        "title": "Título actualizado",
        "body": "Cuerpo actualizado",
        "userId": 1
    }

    response = requests.put(f"{api}/posts/1", json=datos_actualizados)

    assert response.status_code == 200

    actualizado = response.json()
    assert actualizado["title"] == "Título actualizado"


# ─── DELETE — eliminar datos ──────────────────────────────────
def test_delete_post(api):
    response = requests.delete(f"{api}/posts/1")

    # DELETE exitoso retorna 200
    assert response.status_code == 200


# ─── PARAMETRIZE + REQUESTS — combinación poderosa ───────────
@pytest.mark.parametrize("user_id", [1, 2, 3, 4, 5])
def test_get_usuarios_validos(api, user_id):
    """Verifica que los primeros 5 usuarios existen."""
    response = requests.get(f"{api}/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["id"] == user_id


@pytest.mark.parametrize("user_id", [0, -1, 9999])
def test_get_usuarios_invalidos(api, user_id):
    """Verifica que usuarios inválidos retornan 404."""
    response = requests.get(f"{api}/users/{user_id}")
    assert response.status_code == 404
