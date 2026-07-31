from fastapi.testclient import TestClient

from src.app import app


client = TestClient(app)


def test_signup_adds_participant_to_activity():
    activity_name = "Chess Club"
    email = "newstudent@example.com"

    response = client.post(f"/activities/{activity_name}/signup?email={email}")

    assert response.status_code == 200
    assert response.json()["message"] == f"Signed up {email} for {activity_name}"


def test_duplicate_signup_returns_error():
    activity_name = "Chess Club"
    email = "duplicate@example.com"

    first_response = client.post(f"/activities/{activity_name}/signup?email={email}")
    second_response = client.post(f"/activities/{activity_name}/signup?email={email}")

    assert first_response.status_code == 200
    assert second_response.status_code == 400
    assert second_response.json()["detail"] == "Student already signed up for this activity"
