import pytest


def register_user(age1):
    if age1 <= 17:
        return 400
    else:
        return 201

@pytest.mark.parametrize("age, expected_status", [
    (25, 201),
    (18, 201),
    (17, 400),
    (0, 400),
    (-5,400)])

def test_register_api_validation(age, expected_status):
    actual_status = register_user(age)
    assert actual_status == expected_status