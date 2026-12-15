def test_root_redirects_to_activity_page(client):
    response = client.get("/", follow_redirects=False)

    assert response.status_code == 307
    assert response.headers["location"] == "/static/index.html"


def test_get_activities_returns_activity_details(client):
    response = client.get("/activities")

    assert response.status_code == 200
    assert response.json() == {
        "Test Activity": {
            "description": "Test",
            "schedule": "Test",
            "max_participants": 3,
            "participants": ["first@example.com", "second@example.com"],
        },
        "Other Activity": {
            "description": "Test",
            "schedule": "Test",
            "max_participants": 3,
            "participants": ["first@example.com"],
        },
    }


def test_signup_adds_student_only_to_selected_activity(client):
    response = client.post(
        "/activities/Test%20Activity/signup", params={"email": "new@example.com"}
    )

    assert response.status_code == 200
    assert response.json() == {
        "message": "Signed up new@example.com for Test Activity"
    }
    result = client.get("/activities").json()
    assert result["Test Activity"]["participants"] == [
        "first@example.com", "second@example.com", "new@example.com"
    ]
    assert result["Other Activity"]["participants"] == ["first@example.com"]


def test_signup_rejects_duplicate_student(client):
    response = client.post(
        "/activities/Test%20Activity/signup", params={"email": "first@example.com"}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up for this activity"
    participants = client.get("/activities").json()["Test Activity"]["participants"]
    assert participants == ["first@example.com", "second@example.com"]


def test_signup_rejects_unknown_activity(client):
    response = client.post(
        "/activities/Missing%20Activity/signup", params={"email": "new@example.com"}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_signup_requires_email(client):
    response = client.post("/activities/Test%20Activity/signup")

    assert response.status_code == 422
    participants = client.get("/activities").json()["Test Activity"]["participants"]
    assert participants == ["first@example.com", "second@example.com"]
