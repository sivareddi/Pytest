import pytest

@pytest.fixture
def user_data():
    return {
        "username": "admin",
        "password": "admin123" #dummy value
    }

def test_username(user_data):
    assert user_data["username"] == "ADMin".lower()

def test_password(user_data):
    assert user_data["password"] == "admin123"
