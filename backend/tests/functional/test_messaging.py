from tests.conftest import auth_headers


def test_messaging_requires_auth_and_lists_active_contacts(client, member_headers, admin_headers):
    assert client.get("/api/messaging/contacts").status_code == 401
    assert client.get("/api/messaging/contacts", headers=admin_headers).status_code == 200

    response = client.get("/api/messaging/contacts", headers=member_headers)
    assert response.status_code == 200, response.text
    contacts = response.json()
    usernames = {contact["username"] for contact in contacts}
    assert "member" not in usernames
    assert {"ines", "marc", "coach"} <= usernames
    assert all("unread_count" in contact and "is_online" in contact for contact in contacts)


def test_send_message_lists_conversation_and_marks_read(client, member_headers):
    ines_headers = auth_headers(client, "ines", "member123")
    member_id = client.get("/api/auth/me", headers=member_headers).json()["id"]
    ines_id = client.get("/api/auth/me", headers=ines_headers).json()["id"]

    sent = client.post(
        "/api/messaging/messages",
        headers=member_headers,
        json={"recipient_id": ines_id, "body": "  Salut Inès !  "},
    )
    assert sent.status_code == 201, sent.text
    message = sent.json()
    assert message["sender_id"] == member_id
    assert message["recipient_id"] == ines_id
    assert message["body"] == "Salut Inès !"
    assert message["sender_name"] == "Lucas Bernard"
    assert message["read_at"] is None

    inbox = client.get(f"/api/messaging/conversations/{member_id}/messages", headers=ines_headers)
    assert inbox.status_code == 200
    assert [item["body"] for item in inbox.json()] == ["Salut Inès !"]

    contacts = client.get("/api/messaging/contacts", headers=ines_headers).json()
    contact = next(item for item in contacts if item["id"] == member_id)
    assert contact["unread_count"] == 1
    assert contact["last_message"] == "Salut Inès !"
    assert contact["last_message_from_me"] is False
    assert client.get("/api/messaging/unread", headers=ines_headers).json()["unread_count"] == 1

    read = client.post(f"/api/messaging/conversations/{member_id}/read", headers=ines_headers)
    assert read.status_code == 200, read.text
    assert read.json()["updated"] == 1
    assert read.json()["reader_id"] == ines_id
    assert read.json()["peer_id"] == member_id
    assert client.get("/api/messaging/unread", headers=ines_headers).json()["unread_count"] == 0
    history = client.get(
        f"/api/messaging/conversations/{member_id}/messages", headers=ines_headers
    ).json()
    assert history[0]["read_at"] is not None


def test_message_validation_and_permissions(client, member_headers):
    ines_id = client.post(
        "/api/auth/login", json={"username": "ines", "password": "member123"}
    ).json()["user"]["id"]
    member_id = client.get("/api/auth/me", headers=member_headers).json()["id"]

    blank = client.post(
        "/api/messaging/messages",
        headers=member_headers,
        json={"recipient_id": ines_id, "body": "   "},
    )
    assert blank.status_code == 422

    too_long = client.post(
        "/api/messaging/messages",
        headers=member_headers,
        json={"recipient_id": ines_id, "body": "x" * 2001},
    )
    assert too_long.status_code == 422

    self_message = client.post(
        "/api/messaging/messages",
        headers=member_headers,
        json={"recipient_id": member_id, "body": "Moi-même"},
    )
    assert self_message.status_code == 422

    unknown = client.post(
        "/api/messaging/messages",
        headers=member_headers,
        json={"recipient_id": 99999, "body": "Coucou"},
    )
    assert unknown.status_code == 404

    anonymous = client.post(
        "/api/messaging/messages",
        json={"recipient_id": ines_id, "body": "Coucou"},
    )
    assert anonymous.status_code == 401


def test_websocket_delivers_new_message_in_realtime(client, member_headers):
    ines_login = client.post(
        "/api/auth/login", json={"username": "ines", "password": "member123"}
    ).json()
    ines_token = ines_login["access_token"]
    ines_id = ines_login["user"]["id"]
    member_id = client.get("/api/auth/me", headers=member_headers).json()["id"]

    with client.websocket_connect(f"/api/messaging/ws?token={ines_token}") as websocket:
        assert websocket.receive_json() == {"type": "connected", "user_id": ines_id}
        websocket.send_text("ping")
        assert websocket.receive_json() == {"type": "pong"}

        response = client.post(
            "/api/messaging/messages",
            headers=member_headers,
            json={"recipient_id": ines_id, "body": "Message temps réel"},
        )
        assert response.status_code == 201, response.text
        event = websocket.receive_json()
        assert event["type"] == "message.created"
        assert event["message"]["body"] == "Message temps réel"
        assert event["message"]["sender_id"] == member_id


def test_websocket_updates_contact_presence(client, member_headers):
    member_token = member_headers["Authorization"].removeprefix("Bearer ")
    ines_login = client.post(
        "/api/auth/login", json={"username": "ines", "password": "member123"}
    ).json()
    ines_id = ines_login["user"]["id"]

    with client.websocket_connect(f"/api/messaging/ws?token={member_token}") as member_socket:
        assert member_socket.receive_json()["type"] == "connected"
        with client.websocket_connect(
            f"/api/messaging/ws?token={ines_login['access_token']}"
        ) as ines_socket:
            assert ines_socket.receive_json()["type"] == "connected"
            assert member_socket.receive_json() == {
                "type": "presence.changed",
                "user_id": ines_id,
                "is_online": True,
            }
            contacts = client.get("/api/messaging/contacts", headers=member_headers).json()
            assert next(contact for contact in contacts if contact["id"] == ines_id)["is_online"]

        assert member_socket.receive_json() == {
            "type": "presence.changed",
            "user_id": ines_id,
            "is_online": False,
        }
