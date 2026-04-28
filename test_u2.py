"""
Unidad 2 — Headers y autenticación
Correr: pytest test_u2.py -v
"""
import requests
import pytest

BASE = "https://jsonplaceholder.typicode.com"


# ── FIXTURE: headers reutilizables ────────────────────────────
@pytest.fixture
def headers():
    return {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }


# ── TESTS DE HEADERS ──────────────────────────────────────────
def test_request_con_headers(headers):
    response = requests.get(f"{BASE}/posts/1", headers=headers)

    assert response.status_code == 200

def test_response_content_type(headers):
    response = requests.get(f"{BASE}/posts/1", headers=headers)

    # Verifica que el servidor responde con JSON
    assert "application/json" in response.headers["Content-Type"]

def test_post_con_headers(headers):
    nuevo = {"title": "Test headers", "body": "contenido", "userId": 1}
    response = requests.post(f"{BASE}/posts", json=nuevo, headers=headers)
    assert response.status_code == 201
    # TODO: verifica el status code correcto


# ── TESTS DE AUTENTICACIÓN ────────────────────────────────────

# Simulamos autenticación con httpbin — API pública para testear HTTP
HTTPBIN = "https://httpbin.org"

def test_basic_auth_exitosa():
    # httpbin.org/basic-auth/{user}/{pass} valida basic auth
    response = requests.get(
        f"{HTTPBIN}/basic-auth/usuario/contraseña123",
        auth=("usuario", "contraseña123")
    )
    assert response.status_code == 200
    # TODO: verifica el status code de éxito

    data = response.json()
    assert data["authenticated"] is True
    assert data["user"] == "usuario"
    # TODO: verifica que data["user"] == "usuario"

def test_basic_auth_fallida():
    response = requests.get(
        f"{HTTPBIN}/basic-auth/usuario/contraseña123",
        auth=("usuario", "contraseña_incorrecta")
    )
    assert response.status_code == 401 
    # TODO: verifica el status code de "no autorizado"

def test_bearer_token(headers):
    # Agregamos el token al header existente
    headers["Authorization"] = "Bearer mi_token_falso_123"

    response = requests.get(
        f"{HTTPBIN}/bearer",
        headers=headers
    )
    assert response.status_code == 200
    # TODO: verifica el status code de éxito

    data = response.json()
    assert data["authenticated"] is True
    assert data["token"] == "mi_token_falso_123"
    # TODO: verifica que data["token"] == "mi_token_falso_123"

def test_request_headers_llegan_al_servidor():
    # httpbin.org/headers devuelve los headers que mandaste
    mi_header = {"X-Custom-Header": "valor-personalizado"}
    response = requests.get(f"{HTTPBIN}/headers", headers=mi_header)

    assert response.status_code == 200

    data = response.json()
    # Los headers que mandé deben aparecer en la respuesta
    assert "X-Custom-Header" in data["headers"]
    # TODO: verifica que "X-Custom-Header" está en data["headers"]
    assert data["headers"] ["X-Custom-Header"] == "valor-personalizado"
    # TODO: verifica que su valor es "valor-personalizado"