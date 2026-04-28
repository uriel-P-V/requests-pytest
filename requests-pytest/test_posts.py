# test_posts.py
import pytest


def test_get_all_posts(api):
    response = api.get(f"{api.base_url}/posts")
    assert response.status_code == 200

    posts = response.json()
    assert isinstance(posts, list)
    assert len(posts) == 100  # jsonplaceholder siempre regresa 100


def test_get_post_by_id(api):
    post_id = 1

    response = api.get(f"{api.base_url}/posts/{post_id}")
    assert response.status_code == 200

    post = response.json()
    assert "id" in post
    assert "title" in post
    assert "body" in post
    assert "userId" in post


def test_get_nonexistent_post(api):
    response = api.get(f"{api.base_url}/posts/9999")
    assert response.status_code == 404


def test_create_post(api, post_data):
    response = api.post(f"{api.base_url}/posts", json=post_data)
    assert response.status_code == 201

    post = response.json()
    assert post["title"] == post_data["title"]
    assert post["body"] == post_data["body"]
    assert post["userId"] == post_data["userId"]
    assert "id" in post  # API simula creación


def test_update_post(api):
    post_id = 1
    updated_data = {
        "id": post_id,
        "title": "Título actualizado",
        "body": "Contenido actualizado",
        "userId": 1
    }

    response = api.put(f"{api.base_url}/posts/{post_id}", json=updated_data)
    assert response.status_code == 200

    post = response.json()
    assert post["title"] == "Título actualizado"


def test_delete_post(api):
    post_id = 1

    response = api.delete(f"{api.base_url}/posts/{post_id}")
    assert response.status_code == 200


# BONUS: parametrizar con 5 posts válidos
@pytest.mark.parametrize("post_id", [1, 2, 3, 4, 5])
def test_posts_parametrized(api, post_id):
    response = api.get(f"{api.base_url}/posts/{post_id}")
    assert response.status_code == 200

    post = response.json()
    assert post["id"] == post_id
    assert "title" in post
    assert "body" in post
    assert "userId" in post
