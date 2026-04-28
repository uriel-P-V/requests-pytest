"""
Unidad 4 — Manejo de errores y timeouts
Correr: pytest test_u4.py -v
"""
import requests
import pytest

BASE = "https://jsonplaceholder.typicode.com"
HTTPBIN = "https://httpbin.org"


# ── RAISE FOR STATUS ──────────────────────────────────────────
def test_raise_for_status_exitoso():
    response = requests.get(f"{BASE}/posts/1")

    # No lanza excepción porque es 200
    response.raise_for_status()

    assert response.json()["id"] == 1

def test_raise_for_status_error():
    response = requests.get(f"{BASE}/posts/9999")

    assert response.status_code == 404
    with pytest.raises(requests.exceptions.HTTPError):
        response.raise_for_status()
    # TODO: usa pytest.raises para capturar requests.exceptions.HTTPError
    # cuando llamas response.raise_for_status()

def test_raise_for_status_post():
    body = {"title": "test", "body": "contenido", "userId": 1}
    response = requests.post(f"{BASE}/posts", json=body)

    assert response.status_code == 201
    response.raise_for_status()
    assert response.json()["title"] == "test"
    # TODO: llama raise_for_status() y verifica que no lanza excepción
    # luego verifica que response.json()["title"] == "test"


# ── TIMEOUTS ──────────────────────────────────────────────────
def test_request_con_timeout():
    # Un timeout generoso — la API debería responder bien
    response = requests.get(f"{BASE}/posts/1", timeout=10)

    assert response.status_code == 200
    # TODO: verifica status code 200

def test_timeout_corto():
    # httpbin.org/delay/3 tarda 3 segundos en responder
    # con timeout=1 debería lanzar Timeout
    with pytest.raises(requests.exceptions.Timeout):
        requests.get(f"{HTTPBIN}/delay/3", timeout=1)


# ── ERRORES DE CONEXIÓN ───────────────────────────────────────
def test_url_invalida():
    # Una URL que no existe lanza ConnectionError
    with pytest.raises(requests.exceptions.ConnectionError):
        requests.get("https://esta-url-no-existe-jamas.com", timeout=5)


# ── VALIDACIONES COMPLETAS ────────────────────────────────────
def test_validacion_completa_get():
    """Patrón profesional — valida todo en un solo test."""
    response = requests.get(f"{BASE}/users/1", timeout=10)

    # 1. Sin errores HTTP
    response.raise_for_status()

    # 2. Es JSON
    assert "application/json" in response.headers["Content-Type"]

    # 3. Datos correctos
    usuario = response.json()
    assert usuario["id"] == 1
    assert "email" in usuario   
    assert "name" in usuario

def test_validacion_completa_post():
    """Patrón profesional para POST."""
    body = {"title": "QA Test", "body": "contenido", "userId": 1}

    response = requests.post(f"{BASE}/posts", json=body, timeout=10)

    response.raise_for_status()
    assert response.status_code == 201
    assert response.json()["title"] == "QA Test"