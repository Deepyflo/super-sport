from tests.conftest import auth_headers


def _upcoming_class(client, online: bool | None = None) -> dict:
    params = {} if online is None else {"online": str(online).lower()}
    response = client.get("/api/classes", params=params)
    assert response.status_code == 200
    classes = response.json()
    assert classes
    return classes[0]


def test_plans_and_simulated_payment(client, member_headers):
    plans = client.get("/api/plans")
    assert plans.status_code == 200
    assert [plan["code"] for plan in plans.json()] == ["BASIC", "PREMIUM", "KING"]

    response = client.post(
        "/api/subscriptions",
        headers=member_headers,
        json={"plan_code": "PREMIUM", "card_number": "4242 4242 4242 4242"},
    )
    assert response.status_code == 201, response.text
    body = response.json()
    assert body["success"] is True
    assert body["subscription"]["status"] == "ACTIVE"
    assert body["payment"]["status"] == "SUCCESS"
    assert body["payment"]["card_last4"] == "4242"

    duplicate = client.post(
        "/api/subscriptions",
        headers=member_headers,
        json={"plan_code": "BASIC", "card_number": "4242424242424242"},
    )
    assert duplicate.status_code == 422

    payments = client.get("/api/payments/me", headers=member_headers)
    assert payments.status_code == 200
    assert len(payments.json()) == 1

    subscription_id = body["subscription"]["id"]
    cancelled = client.post(
        f"/api/subscriptions/{subscription_id}/cancel", headers=member_headers
    )
    assert cancelled.status_code == 200
    assert cancelled.json()["auto_renew"] is False


def test_declined_payment_creates_no_active_subscription(client, member_headers):
    response = client.post(
        "/api/subscriptions",
        headers=member_headers,
        json={"plan_code": "BASIC", "card_number": "4242424242420000"},
    )
    assert response.status_code == 201
    body = response.json()
    assert body["success"] is False
    assert body["subscription"] is None
    assert body["payment"]["status"] == "DECLINED"

    subscriptions = client.get("/api/subscriptions/me", headers=member_headers)
    assert all(item["status"] != "ACTIVE" for item in subscriptions.json())


def test_booking_requires_subscription_then_applies_plan_rules(client, member_headers):
    presentiel = _upcoming_class(client, online=False)
    refused = client.post(f"/api/classes/{presentiel['id']}/bookings", headers=member_headers)
    assert refused.status_code == 403

    subscribed = client.post(
        "/api/subscriptions",
        headers=member_headers,
        json={"plan_code": "BASIC", "card_number": "4242424242424242"},
    )
    assert subscribed.status_code == 201

    booked = client.post(f"/api/classes/{presentiel['id']}/bookings", headers=member_headers)
    assert booked.status_code == 201, booked.text
    assert booked.json()["is_booked"] is True

    again = client.post(f"/api/classes/{presentiel['id']}/bookings", headers=member_headers)
    assert again.status_code == 409

    my_bookings = client.get("/api/bookings/me", headers=member_headers)
    assert my_bookings.status_code == 200
    booking_id = my_bookings.json()[0]["id"]
    cancelled = client.delete(f"/api/bookings/{booking_id}", headers=member_headers)
    assert cancelled.status_code == 204

    online_class = _upcoming_class(client, online=True)
    refused_online = client.post(f"/api/classes/{online_class['id']}/bookings", headers=member_headers)
    assert refused_online.status_code == 403


def test_premium_can_book_online_class(client, member_headers):
    client.post(
        "/api/subscriptions",
        headers=member_headers,
        json={"plan_code": "PREMIUM", "card_number": "4242424242424242"},
    )
    online_class = _upcoming_class(client, online=True)
    response = client.post(f"/api/classes/{online_class['id']}/bookings", headers=member_headers)
    assert response.status_code == 201, response.text


def test_coach_can_create_live_class(client):
    headers = auth_headers(client, "coach", "coach")
    response = client.post(
        "/api/classes",
        headers=headers,
        json={
            "title": "Cours test",
            "class_type": "HIIT",
            "gym_id": 1,
            "is_online": False,
            "start_at": "2030-01-01T18:00:00Z",
            "duration_min": 45,
            "capacity": 15,
        },
    )
    assert response.status_code == 201, response.text
    assert response.json()["title"] == "Cours test"
