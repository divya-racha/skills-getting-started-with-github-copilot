import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from fastapi.testclient import TestClient
from app import app, activities
client = TestClient(app)

def test_get_activities():
    # Arrange
    url = "/activities"
    # Act
    response = client.get(url)
    # Assert
    assert response.status_code == 200
    assert "Chess Club" in response.json()

def test_signup_and_unregister():
    # Arrange
    email = "test.student@mergington.edu"
    activities["Chess Club"]["participants"] = [p for p in activities["Chess Club"]["participants"] if p != email]
    # Act
    signup = client.post(f"/activities/Chess Club/signup?email={email}")
    duplicate = client.post(f"/activities/Chess Club/signup?email={email}")
    unregister = client.delete(f"/activities/Chess Club/unregister?email={email}")
    # Assert
    assert signup.status_code == 200
    assert duplicate.status_code == 400
    assert unregister.status_code == 200
    assert email not in activities["Chess Club"]["participants"]

def test_signup_unknown_activity():
    # Arrange
    email = "a@mergington.edu"
    # Act
    response = client.post(f"/activities/Nope/signup?email={email}")
    # Assert
    assert response.status_code == 404
