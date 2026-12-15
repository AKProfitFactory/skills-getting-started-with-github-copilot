import pytest
from fastapi.testclient import TestClient

from src import app as app_module


@pytest.fixture
def client(monkeypatch):
    activities = {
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
    monkeypatch.setattr(app_module, "activities", activities)
    with TestClient(app_module.app) as test_client:
        yield test_client
