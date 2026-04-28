# conftest.py — fixtures disponibles para todos los archivos de test
import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="module")
def api():
    """Session HTTP reutilizable con headers base."""
    session = requests.Session()
    session.headers.update({
        "Content-Type": "application/json",
        "Accept": "application/json"
    })
    session.base_url = BASE_URL
    yield session
    session.close()


@pytest.fixture
def post_data():
    """Datos base para crear un post."""
    return {
        "title": "Post de prueba",
        "body": "Contenido de prueba",
        "userId": 1
    }


@pytest.fixture
def user_data():
    """Datos base para verificar un usuario."""
    return {"id": 1, "name": "Leanne Graham"}