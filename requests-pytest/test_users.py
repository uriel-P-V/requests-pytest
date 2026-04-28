import pytest


def test_get_all_users_count(api):
    response = api.get(f"{api.base_url}/users")
    assert response.status_code == 200

    users = response.json()
    assert isinstance(users, list)
    assert len(users) > 0    


def test_get_user_by_id(api, user_data):
    user_id = user_data["id"]

    response = api.get(f"{api.base_url}/users/{user_id}")
    assert response.status_code == 200

    user = response.json()
    assert user["name"] == user_data["name"]
    assert "email" in user


def test_get_nonexistent_user(api):
    response = api.get(f"{api.base_url}/users/9999")
    assert response.status_code == 404


def test_email_contains_at(api):
    response = api.get(f"{api.base_url}/users")
    assert response.status_code == 200

    users = response.json()
    for user in users:
        assert "@" in user["email"], f"Email inválido: {user['email']}"


# BONUS: parametrización con 3 usuarios
@pytest.mark.parametrize("user_id,expected_name", [
    (1, "Leanne Graham"),
    (2, "Ervin Howell"),
    (3, "Clementine Bauch"),
])
def test_users_parametrized(api, user_id, expected_name):
    response = api.get(f"{api.base_url}/users/{user_id}")
    assert response.status_code == 200

    user = response.json()
    assert user["name"] == expected_name
    assert "@" in user["email"]