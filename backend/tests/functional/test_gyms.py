def gym_payload(name: str = "Super SPORT Namur") -> dict:
    return {
        "name": name,
        "description": "Salle avec espace cardio et studio de cours.",
        "address": "10 rue des Sports",
        "city": "Namur",
        "postal_code": "5000",
        "latitude": 50.4669,
        "longitude": 4.8675,
        "opening_hours": {"lun-ven": "06:00 - 22:00", "sam-dim": "08:00 - 18:00"},
        "equipment": ["Musculation", "Cardio"],
        "capacity": 120,
        "image_url": "/assets/gyms/namur.svg",
        "phone": "081 12 34 56",
    }


def test_gym_creation_is_restricted_to_admin(client, member_headers):
    response = client.post("/api/gyms", headers=member_headers, json=gym_payload())

    assert response.status_code == 403
    assert len(client.get("/api/gyms").json()) == 4


def test_admin_can_create_gym_and_slug_is_unique(client, admin_headers):
    response = client.post("/api/gyms", headers=admin_headers, json=gym_payload())

    assert response.status_code == 201, response.text
    gym = response.json()
    assert gym["slug"] == "super-sport-namur"
    assert gym["latitude"] == 50.4669
    assert gym["longitude"] == 4.8675
    assert gym["opening_hours"]["lun-ven"] == "06:00 - 22:00"
    assert gym["equipment"] == ["Musculation", "Cardio"]

    duplicate = client.post(
        "/api/gyms", headers=admin_headers, json=gym_payload("Super SPORT Namur")
    )
    assert duplicate.status_code == 201, duplicate.text
    assert duplicate.json()["slug"] == "super-sport-namur-2"


def test_gym_creation_rejects_invalid_coordinates(client, admin_headers):
    payload = gym_payload()
    payload["latitude"] = 91

    response = client.post("/api/gyms", headers=admin_headers, json=payload)

    assert response.status_code == 422
