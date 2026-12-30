import pytest


def login(username1, password1):
    match username1, password1:
        case ("admin", "admin123"):
            return 200
        case ("wrong", "admin123"):
            return 401
        case ("admin", "wrong123"):
            return 401
        case ("", ""):
            return 400

@pytest.mark.parametrize("username, password, expected_status", [
    ("admin", "admin123", 200),
    ("wrong", "admin123", 401),
    ("admin", "wrong123", 401),
    ("", "", 400)
])

def test_login(username, password, expected_status):
    actual_status = login(username, password)
    assert actual_status == expected_status
