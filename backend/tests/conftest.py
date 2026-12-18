import os

os.environ["SUPERSPORT_DATABASE_URL"] = "sqlite+pysqlite://"
os.environ["SUPERSPORT_SEED_DEMO_DATA"] = "false"
os.environ["SUPERSPORT_JWT_SECRET"] = "test-secret-at-least-32-characters-long"

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database.base import Base
from app.database.seed import seed_demo_data
from app.database.session import get_db
from app.main import app

engine = create_engine(
    "sqlite+pysqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


@pytest.fixture()
def client():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    with TestingSessionLocal() as db:
        seed_demo_data(db)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    # TestClient sans contexte : le lifespan (PostgreSQL) n'est pas exécuté.
    test_client = TestClient(app)
    yield test_client
    app.dependency_overrides.clear()


def auth_headers(client: TestClient, username: str, password: str) -> dict[str, str]:
    response = client.post("/api/auth/login", json={"username": username, "password": password})
    assert response.status_code == 200, response.text
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


@pytest.fixture()
def member_headers(client):
    return auth_headers(client, "member", "member")


@pytest.fixture()
def admin_headers(client):
    return auth_headers(client, "admin", "admin")
