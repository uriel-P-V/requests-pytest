import pytest


def test_get_comments_by_post(api):
    post_id = 1

    response = api.get(f"{api.base_url}/comments", params={"postId": post_id})
    assert response.status_code == 200

    comments = response.json()
    assert isinstance(comments, list)
    assert len(comments) > 0

    # verificar que todos pertenecen al post correcto
    for comment in comments:
        assert comment["postId"] == post_id


def test_comments_have_email(api):
    response = api.get(f"{api.base_url}/comments", params={"postId": 1})
    assert response.status_code == 200

    comments = response.json()

    for comment in comments:
        assert "email" in comment
        assert comment["email"] is not None


def test_comment_email_contains_at(api):
    response = api.get(f"{api.base_url}/comments", params={"postId": 1})
    assert response.status_code == 200

    comments = response.json()

    for comment in comments:
        assert "@" in comment["email"], f"Email inválido: {comment['email']}"


# BONUS: parametrizar con posts 1, 2 y 3
@pytest.mark.parametrize("post_id", [1, 2, 3])
def test_comments_parametrized(api, post_id):
    response = api.get(f"{api.base_url}/comments", params={"postId": post_id})
    assert response.status_code == 200

    comments = response.json()
    assert len(comments) > 0

    for comment in comments:
        assert comment["postId"] == post_id
        assert "email" in comment
        assert "@" in comment["email"]