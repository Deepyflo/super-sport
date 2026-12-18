def test_daily_challenge_rewards_only_after_completion(client, member_headers):
    today = client.get("/api/challenges/today", headers=member_headers)
    assert today.status_code == 200
    challenge = today.json()
    assert challenge["target_value"] > 0

    joined = client.post(f"/api/challenges/{challenge['id']}/join", headers=member_headers)
    assert joined.status_code == 201

    partial = client.post(
        f"/api/challenges/{challenge['id']}/progress",
        headers=member_headers,
        json={"value": challenge["target_value"] - 1},
    )
    assert partial.status_code == 200
    assert partial.json()["participation_status"] == "IN_PROGRESS"
    assert partial.json()["progress_value"] == challenge["target_value"] - 1

    me = client.get("/api/auth/me", headers=member_headers).json()
    xp_before = me["xp"]

    completed = client.post(
        f"/api/challenges/{challenge['id']}/progress",
        headers=member_headers,
        json={"value": challenge["target_value"]},
    )
    assert completed.status_code == 200
    assert completed.json()["participation_status"] == "COMPLETED"

    me_after = client.get("/api/auth/me", headers=member_headers).json()
    assert me_after["xp"] == xp_before + challenge["xp_reward"]

    replay = client.post(
        f"/api/challenges/{challenge['id']}/progress",
        headers=member_headers,
        json={"value": challenge["target_value"] + 5},
    )
    assert replay.status_code == 422

    history = client.get("/api/challenges/me", headers=member_headers)
    assert history.status_code == 200
    assert history.json()[0]["status"] == "COMPLETED"

    leaderboard = client.get("/api/challenges/leaderboard")
    assert leaderboard.status_code == 200
    assert leaderboard.json()[0]["rank"] == 1


def test_health_measurements_bmi_stats_and_goals(client, member_headers):
    created = client.post(
        "/api/health/measurements",
        headers=member_headers,
        json={"weight_kg": 80, "height_cm": 180, "body_fat_pct": 18, "notes": "Test"},
    )
    assert created.status_code == 201, created.text
    measurement = created.json()
    assert measurement["bmi"] == 24.7

    stats = client.get("/api/health/stats", headers=member_headers)
    assert stats.status_code == 200
    body = stats.json()
    assert body["bmi"] == 24.7
    assert body["bmi_label"] == "Corpulence normale"
    assert body["daily_calories_estimate"] > 1000
    assert body["measurement_count"] >= 1

    goal = client.post(
        "/api/health/goals",
        headers=member_headers,
        json={"title": "Perdre 3 kg", "target_value": 74, "current_value": 77, "unit": "kg"},
    )
    assert goal.status_code == 201
    goal_id = goal.json()["id"]

    updated = client.patch(
        f"/api/health/goals/{goal_id}",
        headers=member_headers,
        json={"current_value": 74},
    )
    assert updated.status_code == 200
    assert updated.json()["status"] == "ACHIEVED"


def test_measurement_requires_height_when_unknown(client):
    headers = client.post(
        "/api/auth/register",
        json={"username": "sans_taille", "email": "sans.taille@supersport.fr", "password": "secret123"},
    ).json()
    auth = {"Authorization": f"Bearer {headers['access_token']}"}
    response = client.post(
        "/api/health/measurements", headers=auth, json={"weight_kg": 70}
    )
    assert response.status_code == 422


def test_program_access_depends_on_plan(client, member_headers):
    programs = client.get("/api/programs").json()
    advanced = next(item for item in programs if item["level"] == "ADVANCED")
    refused = client.get(f"/api/programs/{advanced['id']}", headers=member_headers)
    assert refused.status_code == 403

    client.post(
        "/api/subscriptions",
        headers=member_headers,
        json={"plan_code": "KING", "card_number": "4242424242424242"},
    )
    allowed = client.get(f"/api/programs/{advanced['id']}", headers=member_headers)
    assert allowed.status_code == 200
    assert allowed.json()["exercises"]


def test_gyms_and_nutrition_endpoints(client):
    gyms = client.get("/api/gyms")
    assert gyms.status_code == 200
    assert len(gyms.json()) == 4

    detail = client.get("/api/gyms/paris-republique")
    assert detail.status_code == 200
    assert detail.json()["gym"]["city"] == "Paris"

    tip = client.get("/api/nutrition/tips/today")
    assert tip.status_code == 200
    assert tip.json()["title"]

    recipes = client.get("/api/nutrition/recipes")
    assert recipes.status_code == 200
    assert len(recipes.json()) >= 6


def test_dashboard_summary(client, member_headers):
    response = client.get("/api/dashboard/me", headers=member_headers)
    assert response.status_code == 200
    body = response.json()
    assert body["user_level"] >= 1
    assert body["recommendations"]
    assert body["today_challenge"] is not None
