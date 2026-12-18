from tests.conftest import auth_headers


def test_demo_accounts_can_login(client):
    for username in ("admin", "coach", "member"):
        response = client.post("/api/auth/login", json={"username": username, "password": username})
        assert response.status_code == 200
        body = response.json()
        assert body["user"]["role"] == username.upper()
        assert body["access_token"]


def test_invalid_credentials_are_rejected(client):
    response = client.post("/api/auth/login", json={"username": "member", "password": "wrong"})
    assert response.status_code == 401


def test_member_cannot_access_user_administration(client, member_headers):
    response = client.get("/api/users", headers=member_headers)
    assert response.status_code == 403


def test_admin_creates_and_deactivates_user(client, admin_headers):
    response = client.post(
        "/api/users",
        headers=admin_headers,
        json={
            "username": "nouveau",
            "email": "nouveau@supersport.fr",
            "password": "secret123",
            "first_name": "Nou",
            "last_name": "Veau",
            "role": "MEMBER",
        },
    )
    assert response.status_code == 201, response.text
    user_id = response.json()["id"]

    response = client.patch(
        f"/api/users/{user_id}/activation", headers=admin_headers, params={"active": False}
    )
    assert response.status_code == 200
    assert response.json()["is_active"] is False

    login = client.post("/api/auth/login", json={"username": "nouveau", "password": "secret123"})
    assert login.status_code == 403


def test_register_and_profile_update(client):
    response = client.post(
        "/api/auth/register",
        json={
            "username": "camille",
            "email": "camille@supersport.fr",
            "password": "secret123",
            "first_name": "Camille",
            "last_name": "Durand",
        },
    )
    assert response.status_code == 201
    headers = {"Authorization": f"Bearer {response.json()['access_token']}"}

    duplicate = client.post(
        "/api/auth/register",
        json={
            "username": "camille",
            "email": "autre@supersport.fr",
            "password": "secret123",
        },
    )
    assert duplicate.status_code == 409

    profile = client.patch(
        "/api/auth/me", headers=headers, json={"fitness_goal": "Courir un 10 km"}
    )
    assert profile.status_code == 200
    assert profile.json()["fitness_goal"] == "Courir un 10 km"

    password = client.post(
        "/api/auth/me/password",
        headers=headers,
        json={"current_password": "secret123", "new_password": "nouveaupass"},
    )
    assert password.status_code == 204
    assert auth_headers(client, "camille", "nouveaupass")
