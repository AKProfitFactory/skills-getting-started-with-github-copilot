import pytest


def test_unregister_updates_only_the_selected_activity(client):
    response = client.delete(
        "/activities/Test%20Activity/signup", params={"email": "first@example.com"}
    )

    assert response.status_code == 200
    assert response.json() == {
        "message": "Unregistered first@example.com from Test Activity"
    }
    result = client.get("/activities").json()
    assert result["Test Activity"]["participants"] == ["second@example.com"]
    assert result["Other Activity"]["participants"] == ["first@example.com"]


@pytest.mark.parametrize(
    ("activity", "email", "detail"),
    [
        ("Missing Activity", "first@example.com", "Activity not found"),
        ("Test Activity", "missing@example.com", "Student not signed up for this activity"),
    ],
)
def test_unregister_rejects_unknown_activity_or_participant(client, activity, email, detail):
    response = client.delete(f"/activities/{activity}/signup", params={"email": email})

    assert response.status_code == 404
    assert response.json()["detail"] == detail
    participants = client.get("/activities").json()["Test Activity"]["participants"]
    assert participants == ["first@example.com", "second@example.com"]


def test_unregister_requires_email(client):
    response = client.delete("/activities/Test%20Activity/signup")

    assert response.status_code == 422
    participants = client.get("/activities").json()["Test Activity"]["participants"]
    assert participants == ["first@example.com", "second@example.com"]
