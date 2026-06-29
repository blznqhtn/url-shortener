import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.main import app
from src.database.database import Base, get_db

# Use an in-memory SQLite database for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

@pytest.fixture(autouse=True)
def run_around_tests():
    # Setup: create tables before each test
    Base.metadata.create_all(bind=engine)
    yield
    # Teardown: drop tables after each test
    Base.metadata.drop_all(bind=engine)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert "Shorty" in response.text

def test_create_short_url():
    response = client.post(
        "/api/v1/shorten",
        json={"original_url": "https://www.google.com"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["original_url"] == "https://www.google.com/"
    assert "short_id" in data
    assert len(data["short_id"]) == 7

def test_create_short_url_custom_alias():
    response = client.post(
        "/api/v1/shorten",
        json={
            "original_url": "https://www.github.com",
            "custom_alias": "my-github"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["short_id"] == "my-github"

def test_redirect_to_url():
    # First, create a short URL
    create_resp = client.post(
        "/api/v1/shorten",
        json={"original_url": "https://www.python.org"}
    )
    short_id = create_resp.json()["short_id"]

    # Now, test the redirect (disable redirects in the client to check the Location header)
    redirect_resp = client.get(f"/{short_id}", follow_redirects=False)
    assert redirect_resp.status_code == 307
    assert redirect_resp.headers["location"] == "https://www.python.org/"

def test_url_stats():
    # Create a short URL
    create_resp = client.post(
        "/api/v1/shorten",
        json={"original_url": "https://fastapi.tiangolo.com"}
    )
    short_id = create_resp.json()["short_id"]

    # Trigger a click
    client.get(f"/{short_id}", follow_redirects=False)

    # Check stats
    stats_resp = client.get(f"/api/v1/stats/{short_id}")
    assert stats_resp.status_code == 200
    stats_data = stats_resp.json()
    assert stats_data["clicks"] == 1
    assert stats_data["short_id"] == short_id
